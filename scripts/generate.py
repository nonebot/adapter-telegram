"""从 Telegram 官方 Bot API 文档生成模型、请求参数类型和 API 方法。"""

import re
import sys
from html import unescape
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
DOCS = "https://core.telegram.org/bots/api"


Identifier = Annotated[str, StringConstraints(pattern=r"^[A-Za-z_]\w*$")]
TypeName = Annotated[str, StringConstraints(pattern=r"^(?:Array of )*[A-Za-z_]\w*$")]


class Field(BaseModel):
    name: Identifier
    types: list[Identifier]
    dimensions: int
    required: bool
    description: str


class TelegramType(BaseModel):
    fields: list[Field] = []
    subtypes: list[Identifier] = []


class Method(BaseModel):
    fields: list[Field] = []
    returns: list[TypeName]


class Spec(BaseModel):
    version: str
    types: dict[Identifier, TelegramType]
    methods: dict[Identifier, Method]


PRIMITIVES = {
    "Integer": "int",
    "Float": "float",
    "String": "str",
    "Boolean": "bool",
    "True": "Literal[True]",
}


def text(fragment: str) -> str:
    # 文档里的骰子等表情由图片展示，字符保存在 alt 属性里。
    fragment = re.sub(r'<img\b[^>]*\balt="([^"]*)"[^>]*>', r"\1", fragment)
    plain = unescape(re.sub(r"<[^>]+>", "", fragment))
    return " ".join(plain.split()).replace("“", '"').replace("”", '"')


def parse_fields(table: str, *, method: bool) -> list[Field]:
    fields = []
    for row in re.findall(r"<tr\b[^>]*>(.*?)</tr>", table, re.S):
        cells = [text(cell) for cell in re.findall(r"<td\b[^>]*>(.*?)</td>", row, re.S)]
        if not cells:
            continue
        if method:
            name, kind, requirement, description = cells
            required = requirement == "Yes"
        else:
            name, kind, description = cells
            required = not description.startswith("Optional.")
        # 相册的多种媒体共用一个 Array of 前缀；键盘等字段则有多层数组。
        dimensions = 0
        while kind.startswith("Array of "):
            dimensions += 1
            kind = kind.removeprefix("Array of ")
        fields.append(
            Field(
                name=name,
                types=re.split(r", | and | or ", kind),
                dimensions=dimensions,
                required=required,
                description=description,
            )
        )
    return fields


def parse_returns(description: str, names: set[str]) -> list[str]:
    # 返回值写在说明段落里。编辑消息等方法会用分号分隔两种成功结果。
    returns = []
    for clause in re.split(r"(?<=[.;])\s+", description):
        if not re.search(r"\breturn(?:s|ed)?\b", clause, re.I):
            continue
        for prefix, name in re.findall(r"\b(Array of )?([A-Z]\w*)\b", clause):
            if name in names or name in PRIMITIVES:
                returns.append(prefix + name)
    return list(dict.fromkeys(returns))


def parse_document(html: str) -> Spec:
    version = re.search(r"<strong>Bot API (\d+\.\d+)</strong>", html)
    if not version:
        raise ValueError("官方文档中缺少 Bot API 版本号")
    sections = {}
    for heading, section in re.findall(
        r"<h4\b[^>]*>(.*?)</h4>(.*?)(?=<h[34]\b|\Z)", html, re.S
    ):
        name = text(heading)
        if re.fullmatch(r"[A-Za-z]\w*", name):
            sections[name] = section
    names = {name for name in sections if name[0].isupper()}
    types = {}
    methods = {}
    for name, section in sections.items():
        intro, _, table = section.partition("<table")
        fields = parse_fields(table, method=name not in names)
        if name not in names:
            returns = parse_returns(text(intro), names)
            if not returns:
                raise ValueError(f"无法识别 {name} 的返回类型")
            methods[name] = Method(fields=fields, returns=returns)
        else:
            subtypes = re.findall(r'<li>\s*<a href="#\w+">(\w+)</a>', intro)
            types[name] = TelegramType(fields=fields, subtypes=subtypes)
    return Spec(version=version[1], types=types, methods=methods)


def python_type(name: str) -> str:
    if name.startswith("Array of "):
        return f"list[{python_type(name.removeprefix('Array of '))}]"
    return PRIMITIVES.get(name, name)


def literal(values: Iterable[str]) -> str:
    options = ", ".join(map(repr, dict.fromkeys(values)))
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


def field_type(owner: str, field: Field) -> tuple[str, str]:
    name = field.name
    description = field.description
    annotation = " | ".join(map(python_type, field.types))
    default = ""
    if field.types == ["True"]:
        default = "True"
    elif (owner, name) == ("InaccessibleMessage", "date"):
        annotation, default = "Literal[0]", "0"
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
            annotation, default = literal([tag[1]]), repr(tag[1])
        elif name in ENUM_FIELDS:
            options = re.findall(r'"([^"\n]+)"', description)
            if len(options) > 1:
                annotation = literal(options)
    for _ in range(field.dimensions):
        annotation = f"list[{annotation}]"
    if not field.required:
        annotation += " | None"
        default = "None"
    return annotation, default


def declaration(owner: str, field: Field, defined: set[str]) -> str:
    name = field.name
    annotation, default = field_type(owner, field)
    if keyword.iskeyword(name):
        default = f'Field({default + ", " if default else ""}alias="{name}")'
        name += "_"
    if any(t not in defined for t in field.types):
        annotation = repr(annotation)
    return f"{name}: {annotation}" + (f" = {default}" if default else "")


def render_models(spec: Spec) -> str:
    dice = next(f for f in spec.methods["sendDice"].fields if f.name == "emoji")
    emoji = literal(re.findall(r'"([^"\n]+)"', dice.description))
    action = next(
        f for f in spec.methods["sendChatAction"].fields if f.name == "action"
    )
    actions = literal(re.findall(r"\b([a-z_]+) (?:for |or )", action.description))
    lines = [
        "from typing import Annotated, Literal",
        "from typing_extensions import TypeAliasType",
        "from pydantic import BaseModel, ConfigDict, Field",
        "from .upload import InputFile as InputFile",
        'ParseMode = Literal["MarkdownV2", "Markdown", "HTML"]',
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
            emit(ref)

        if name == "MaybeInaccessibleMessage" and "Message" not in defined:
            # Message.pinned_message 也引用这个联合，等 Message 定义后再声明。
            visiting.remove(name)
            return
        if name == "RichText":
            # RichText 除了列表中列出的节点，也可以是字符串或递归数组。
            nodes = " | ".join(item.subtypes)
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
                lines.append("    " + declaration(name, field, defined))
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


def model_imports(spec: Spec, body: str) -> str:
    names = set(re.findall(r"\b[A-Z]\w*", body)) & (
        spec.types.keys() | {"ParseMode", "DiceEmoji", "ChatActionType"}
    )
    return f"from .model import ({', '.join(sorted(names))})\n" if names else ""


def params_name(method: str) -> str:
    return f"{method[0].upper()}{method[1:]}Params"


def render_params(spec: Spec) -> str:
    lines = []
    for name, method in spec.methods.items():
        if not method.fields:
            continue
        lines.append(f"class {params_name(name)}(TypedDict):")
        for field in method.fields:
            annotation, _ = field_type(name, field)
            if not field.required:
                annotation = f"NotRequired[{annotation}]"
            lines.append(f"    {field.name}: {annotation}")
    body = "\n".join(lines)
    return (
        "from typing import Literal, NotRequired, TypedDict\n"
        f"{model_imports(spec, body)}\n{body}\n"
    )


def render_api(spec: Spec) -> str:
    methods = []
    for name, method in spec.methods.items():
        snake = re.sub(r"[A-Z]", lambda m: "_" + m[0].lower(), name)
        result = " | ".join(map(python_type, method.returns))
        model = spec.types.get(result)
        validate = (
            f"{result}.model_validate"
            if model and not model.subtypes
            else f"_type_adapter({result}).validate_python"
        )
        signature = "self"
        call = f'"{name}"'
        if method.fields:
            signature += f", **kwargs: Unpack[params.{params_name(name)}]"
            if any(not field.required for field in method.fields):
                # Hook 仍然只接收实际参与请求的参数，保留 False、0 和空列表。
                call += ", **{k: v for k, v in kwargs.items() if v is not None}"
            else:
                call += ", **kwargs"
        methods.append(
            f"    async def {snake}({signature}) -> {result}:\n"
            f'        """{DOCS}#{name.lower()}"""\n'
            f"        response = await self.call_api({call})\n"
            f"        return {validate}(response)"
        )
    body = "\n\n".join(methods)
    return (
        "from typing import Literal, Unpack\n"
        "from functools import cache\n"
        "from pydantic import TypeAdapter\n"
        "from nonebot.adapters import Bot as BaseBot\n"
        "from . import params\n"
        f"{model_imports(spec, body)}\n"
        "_type_adapter = cache(TypeAdapter)\n\n"
        "class API(BaseBot):\n" + body + "\n"
    )


def format_module(path: Path, code: str, version: str) -> str:
    code = f"# Telegram Bot API {version}，由 scripts/generate.py 生成。\n" + code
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
    parser.add_argument("--check", action="store_true", help="仅检查生成结果是否一致")
    args = parser.parse_args()
    response = httpx.get(DOCS, headers={"Accept": "text/html"}, timeout=30)
    spec = parse_document(response.raise_for_status().text)
    files = {
        PACKAGE / "model.py": render_models(spec),
        PACKAGE / "params.py": render_params(spec),
        PACKAGE / "api.py": render_api(spec),
    }
    formatted = {
        path: format_module(path, code, spec.version) for path, code in files.items()
    }
    for path, code in formatted.items():
        if path.is_file() and path.read_text(encoding="utf-8") == code:
            continue
        if args.check:
            sys.exit(f"{path.name} 与官方文档不一致，请运行 uv run scripts/generate.py")
        path.write_text(code, encoding="utf-8")
    sys.stdout.write(f"Telegram Bot API {spec.version}\n")


if __name__ == "__main__":
    main()
