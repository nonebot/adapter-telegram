"""从 telegram-bot-api-spec 生成 Telegram 模型和 NoneBot 的 API 类型声明。"""

import re
import sys
import json
from typing import Annotated
import keyword
from pathlib import Path
import argparse
import subprocess
from collections.abc import Iterable

import httpx
from pydantic import BaseModel, StringConstraints

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "nonebot/adapters/telegram"
LOCK = Path(__file__).with_name("telegram.json")
REPO = "https://api.github.com/repos/PaulSonOfLars/telegram-bot-api-spec"
DOCS = "https://core.telegram.org/bots/api"


Identifier = Annotated[str, StringConstraints(pattern=r"^[A-Za-z_]\w*$")]
TypeName = Annotated[str, StringConstraints(pattern=r"^(?:Array of )*[A-Za-z_]\w*$")]


class Field(BaseModel):
    name: Identifier
    types: list[TypeName]
    required: bool
    description: str


class TelegramType(BaseModel):
    fields: list[Field] = []
    subtypes: list[TypeName] = []


class Method(BaseModel):
    fields: list[Field] = []
    returns: list[TypeName]
    description: list[str]


class Spec(BaseModel):
    version: str
    types: dict[Identifier, TelegramType]
    methods: dict[Identifier, Method]


class Source(BaseModel):
    version: str
    revision: str
    true_fields: dict[str, list[str]]


def fetch_spec(revision: str) -> Spec:
    response = httpx.get(
        f"{REPO}/contents/api.json",
        params={"ref": revision},
        headers={"Accept": "application/vnd.github.raw+json"},
        timeout=30,
    )
    response.raise_for_status()
    return Spec.model_validate_json(response.content)


def check_reference(spec: Spec, html: str) -> dict[str, list[str]]:
    """核对官网表格，补回上游 JSON 合并进 Boolean 的 True 类型。"""
    current = re.search(r"<strong>(Bot API [\d.]+)</strong>", html)
    if not current or current[1] != spec.version:
        raise ValueError(f"官方文档版本与 {spec.version} 不符")
    sections = dict(
        re.findall(r"<h4>[^\n]*?</a>(\w+)</h4>(.*?)(?=<h[34]>|\Z)", html, re.S)
    )
    definitions = spec.types | spec.methods
    if sections.keys() != definitions.keys():
        raise ValueError(
            f"官方文档与规范的条目差异：{sections.keys() ^ definitions.keys()}"
        )
    flags = {}
    for name, item in definitions.items():
        rows = re.findall(
            r"<tr>\s*<td>(\w+)</td>\s*<td>(.*?)</td>\s*<td>(.*?)</td>",
            sections[name],
            re.S,
        )
        if len(rows) != len(item.fields):
            raise ValueError(f"{name} 的字段数量与官方文档不一致")
        for (key, kind, hint), field in zip(rows, item.fields, strict=True):
            kind = re.sub(r"<[^>]+>", "", kind)
            required = (
                hint == "Yes"
                if isinstance(item, Method)
                else not hint.startswith("<em>Optional</em>")
            )
            if kind == "True":
                flags.setdefault(name, []).append(key)
                kind = "Boolean"
            expected = " or ".join(field.types)
            if (name, key) == ("sendMediaGroup", "media"):
                elements = [t.removeprefix("Array of ") for t in field.types]
                expected = (
                    "Array of " + ", ".join(elements[:-1]) + " and " + elements[-1]
                )
            if (key, kind, required) != (field.name, expected, field.required):
                raise ValueError(f"{name}.{key} 的字段、类型或必填状态与官方文档不一致")
    return flags


PRIMITIVES = {
    "Integer": "int",
    "Float": "float",
    "String": "str",
    "Boolean": "bool",
    "True": "Literal[True]",
}


def python_type(name: str) -> str:
    if name.startswith("Array of "):
        return f"list[{python_type(name.removeprefix('Array of '))}]"
    return PRIMITIVES.get(name, name)


def literal(values: Iterable[str]) -> str:
    options = ", ".join(
        json.dumps(v, ensure_ascii=False) for v in dict.fromkeys(values)
    )
    return f"Literal[{options}]"


# 这些字段的文档用引号列举取值。示例 URL、用户名等自由文本也有引号。
ENUM_FIELDS = {
    "type",
    "codec",
    "state",
    "currency",
    "reason",
    "style",
    "chat_type",
    "rarity",
    "origin",
    "last_resale_currency",
    "sticker_type",
    "point",
    "format",
    "align",
    "valign",
    "thumbnail_mime_type",
    "mime_type",
    "transaction_type",
    "result",
    "callback_query_mode",
    "sticker_format",
}


def declaration(owner: str, field: Field, source: Source, defined: set[str]) -> str:
    name = field.name
    description = field.description
    annotation = " | ".join(map(python_type, field.types))
    default = ""
    if name in source.true_fields.get(owner, ()):
        annotation, default = "Literal[True]", "True"
    elif (owner, name) == ("InaccessibleMessage", "date"):
        annotation, default = "Literal[0]", "0"
    elif (owner, name) == ("sendMediaGroup", "media"):
        # 同一个相册可以混合多种媒体。
        items = " | ".join(t.removeprefix("Array of ") for t in field.types)
        annotation = f"list[{items}]"
    elif field.types == ["String"]:
        if "attach://" in description:
            annotation = "str | InputFile"
        elif name.endswith("parse_mode"):
            annotation = "ParseMode"
        elif (owner, name) == ("sendChatAction", "action"):
            annotation = "ChatActionType"
        elif name == "emoji" and owner in {"Dice", "sendDice"}:
            annotation = "DiceEmoji"
        elif (owner, name) == ("KeyboardButtonPollType", "type"):
            annotation = 'Literal["quiz", "regular"]'
        elif name in {"type", "status", "source"} and (
            tag := re.search(r'(?:always|must be) "?([a-z0-9_]+)"?\.?$', description)
        ):
            annotation, default = literal([tag[1]]), json.dumps(tag[1])
        elif name in ENUM_FIELDS:
            options = re.findall(r'"([^"\n]+)"', description)
            if len(options) > 1:
                annotation = literal(options)
    if not field.required:
        annotation += " | None"
        default = "None"
    if keyword.iskeyword(name):
        default = f'Field({default + ", " if default else ""}alias="{name}")'
        name += "_"
    if any(t.replace("Array of ", "") not in defined for t in field.types):
        annotation = json.dumps(annotation)
    return f"{name}: {annotation}" + (f" = {default}" if default else "")


def render_models(spec: Spec, source: Source) -> str:
    dice = next(f for f in spec.methods["sendDice"].fields if f.name == "emoji")
    emoji = literal(re.findall(r'"([^"\n]+)"', dice.description))
    action = next(
        f for f in spec.methods["sendChatAction"].fields if f.name == "action"
    )
    actions = literal(re.findall(r"\b([a-z_]+) (?:for |or )", action.description))
    lines = [
        "from typing import Annotated, Literal",
        "from pathlib import Path",
        "from typing_extensions import TypeAliasType",
        "from pydantic import BaseModel, ConfigDict, Field",
        'ParseMode = Literal["MarkdownV2", "Markdown", "HTML"]',
        "InputFile = bytes | Path | tuple[str, bytes]",
        f"DiceEmoji = {emoji}",
        f"ChatActionType = {actions}",
    ]
    defined = {*PRIMITIVES, "InputFile"}
    visiting: set[str] = set()

    def emit(name: str) -> None:
        if name in defined or name in visiting:
            return
        visiting.add(name)
        item = spec.types[name]
        for ref in item.subtypes or [t for f in item.fields for t in f.types]:
            emit(ref.replace("Array of ", ""))

        if name == "MaybeInaccessibleMessage" and "Message" not in defined:
            # Message.pinned_message 也引用这个联合，等 Message 定义后再声明。
            visiting.remove(name)
            return
        if name == "RichText":
            nodes = " | ".join(
                t for t in item.subtypes if t not in {"String", "Array of RichText"}
            )
            lines.extend(
                [
                    'RichTextList = TypeAliasType("RichTextList", list["RichText"])',
                    f"RichTextElement = Annotated[{nodes}, "
                    'Field(discriminator="type")]',
                    "RichText = str | RichTextList | RichTextElement",
                ]
            )
        elif item.subtypes:
            variants = item.subtypes
            if name == "MaybeInaccessibleMessage":
                # date=0 的不可访问消息同时也满足 Message 的必填字段。
                variants = sorted(variants, key=lambda variant: variant == "Message")
            union = " | ".join(map(python_type, variants))
            if name in {"RichBlock", "InputRichBlock"}:
                union = f'Annotated[{union}, Field(discriminator="type")]'
            lines.append(f"{name} = {union}")
        else:
            lines.append(f"class {name}(BaseModel):")
            if name == "UniqueGiftColors":
                lines.append(
                    "    # Pydantic 2.7–2.9 默认保留整个 model_ 前缀。\n"
                    "    model_config = ConfigDict(protected_namespaces="
                    '("model_validate", "model_dump"))'
                )
            for field in item.fields:
                lines.append("    " + declaration(name, field, source, defined))
            if not item.fields:
                lines.append("    pass")
        defined.add(name)
        visiting.remove(name)
        if name == "Message":
            emit("MaybeInaccessibleMessage")

    for name in spec.types:
        emit(name)
    lines.append("# 在事件模块继承 Message 前解析递归引用。\nMessage.model_rebuild()")
    return "\n".join(lines)


def render_api(spec: Spec, source: Source) -> str:
    defined = spec.types.keys() | PRIMITIVES.keys()
    methods = []
    results = []
    for name, method in spec.methods.items():
        snake = re.sub(r"[A-Z]", lambda m: "_" + m[0].lower(), name)
        result = " | ".join(
            "Literal[True]"
            if t == "Boolean"
            and any(
                re.search(r"\b(?:Returns? True|True is returned)\b", d, re.I)
                for d in method.description
            )
            else python_type(t)
            for t in method.returns
        )
        results.append(f'    "{snake}": {result},')
        args = ["self, *," if method.fields else "self"]
        for field in method.fields:
            param = declaration(name, field, source, defined) + ","
            if field.name == "timeout":
                param += "  # noqa: ASYNC109 - Telegram long polling parameter"
            args.append(param)
        signature = "\n".join(args) + "\n"
        methods.append(
            f"        async def {snake}({signature}) -> {result}:\n"
            f'            """{DOCS}#{name.lower()}"""\n'
            "            ..."
        )
    body = "\n\n".join(methods)
    imports = set(re.findall(r"\b[A-Z]\w*", body)) & (
        spec.types.keys() | {"ParseMode", "DiceEmoji", "ChatActionType"}
    )
    return (
        "from typing import TYPE_CHECKING, Literal\n"
        f"from .model import ({', '.join(sorted(imports))})\n\n"
        "if TYPE_CHECKING:\n"
        "    from typing_extensions import TypeForm\n"
        "    RESULT_TYPES: dict[str, TypeForm[object]]\n\n"
        "RESULT_TYPES = {\n" + "\n".join(results) + "\n}\n\n"
        "class API:\n    if TYPE_CHECKING:\n" + body + "\n"
    )


def format_module(path: Path, code: str, source: Source) -> str:
    code = (
        f"# Telegram Bot API {source.version}，由 scripts/generate.py 生成。\n" + code
    )
    for command in (["check", "--select", "I", "--fix", "--quiet"], ["format"]):
        code = subprocess.run(
            ["ruff", *command, "--stdin-filename", str(path), "-"],
            input=code,
            stdout=subprocess.PIPE,
            encoding="utf-8",
            cwd=ROOT,
            check=True,
        ).stdout
    compile(code, str(path), "exec")
    return code


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", help="要适配的 Bot API 版本，默认使用已锁定版本")
    parser.add_argument(
        "--spec", type=Path, help="使用本地 api.json 离线生成已锁定版本"
    )
    parser.add_argument("--check", action="store_true", help="仅检查生成结果是否一致")
    args = parser.parse_args()
    source = Source.model_validate_json(LOCK.read_bytes())
    if args.version and args.version != source.version:
        if args.check or args.spec:
            parser.error("更新版本时需要在线核对上游规范")
        head = httpx.get(f"{REPO}/commits/main", timeout=30).raise_for_status()
        revision = head.json()["sha"]
        spec = fetch_spec(revision)
        if spec.version != f"Bot API {args.version}":
            parser.error(f"上游当前版本为 {spec.version}")
        html = (
            httpx.get(DOCS, headers={"Accept": "text/html"}, timeout=30)
            .raise_for_status()
            .text
        )
        source = Source(
            version=args.version,
            revision=revision,
            true_fields=check_reference(spec, html),
        )
    else:
        spec = (
            Spec.model_validate_json(args.spec.read_bytes())
            if args.spec
            else fetch_spec(source.revision)
        )
    if spec.version != f"Bot API {source.version}":
        parser.error(f"规范版本 {spec.version} 与锁定版本 {source.version} 不符")
    files = {LOCK: source.model_dump_json(indent=2) + "\n"}
    for filename, render in [("model.py", render_models), ("api.py", render_api)]:
        path = PACKAGE / filename
        files[path] = format_module(path, render(spec, source), source)
    for path, text in files.items():
        if path.is_file() and path.read_text(encoding="utf-8") == text:
            continue
        if args.check:
            sys.exit(f"{path.name} 与生成结果不一致，请运行 uv run scripts/generate.py")
        path.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
