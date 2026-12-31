import json
from typing import TypeGuard
from pathlib import Path
from collections.abc import Mapping

import anyio
from pydantic import BaseModel, JsonValue
from pydantic_core import to_json, to_jsonable_python

from nonebot.utils import UNSET
from nonebot.drivers import DEFAULT_TIMEOUT, Request, Timeout, Response

from .model import InputFile
from .config import BotConfig
from .exception import ActionFailed, NetworkError, ApiNotAvailable


def is_input_file(value: object) -> TypeGuard[InputFile]:
    return isinstance(value, bytes | Path) or (
        isinstance(value, tuple)
        and len(value) == 2
        and isinstance(value[0], str)
        and isinstance(value[1], bytes)
    )


def _encode_nested(value: object, uploads: dict[str, InputFile]) -> JsonValue:
    if value is None or isinstance(value, str | int | float):
        return value
    if isinstance(value, BaseModel):
        value = value.model_dump(by_alias=True, exclude_none=True)
    if isinstance(value, dict):
        return {
            k: _encode_nested(v, uploads) for k, v in value.items() if v is not None
        }
    if isinstance(value, list):
        return [_encode_nested(item, uploads) for item in value]
    if is_input_file(value):
        # 引用 multipart 字段名，允许多个附件使用相同文件名。
        part = f"upload{len(uploads)}"
        uploads[part] = value
        return f"attach://{part}"
    return to_jsonable_python(value)


def encode_params(
    data: Mapping[str, object],
) -> tuple[dict[str, JsonValue], dict[str, InputFile]]:
    params: dict[str, JsonValue] = {}
    uploads: dict[str, InputFile] = {}
    for key, value in data.items():
        if value is None:
            continue
        if is_input_file(value):
            uploads[key] = value
        else:
            params[key] = _encode_nested(value, uploads)

    # 嵌套附件也会触发 multipart，遍历完所有参数后再编码表单字段。
    if uploads:
        for key, param in params.items():
            if not isinstance(param, str):
                params[key] = to_json(param).decode()
    return params, uploads


async def read_file(name: str, file: InputFile) -> tuple[str, bytes]:
    if isinstance(file, Path):
        return file.name, await anyio.Path(file).read_bytes()
    if isinstance(file, bytes):
        if file.startswith((b"GIF87a", b"GIF89a")):
            name += ".gif"
        return name, file
    return file


async def build_request(
    config: BotConfig,
    api: str,
    data: Mapping[str, object],
    *,
    proxy: str | None,
) -> Request:
    """构造 Telegram Bot API 请求。"""
    first, *rest = api.split("_")
    method = first + "".join(word.capitalize() for word in rest)
    test = "/test" if config.is_test else ""
    timeout = UNSET
    if method == "getUpdates":
        wait = data.get("timeout")
        if isinstance(wait, int | float) and not isinstance(wait, bool):
            # HTTP 读取超时需要覆盖 Telegram 服务端的长轮询等待时间。
            timeout = Timeout(
                total=DEFAULT_TIMEOUT.total,
                connect=DEFAULT_TIMEOUT.connect,
                read=wait + 5.0,
            )

    params, uploads = encode_params(data)
    return Request(
        "POST",
        f"{config.api_server}bot{config.token}{test}/{method}",
        data=params if uploads else None,
        json=None if uploads else params,
        files={name: await read_file(name, file) for name, file in uploads.items()},
        timeout=timeout,
        proxy=proxy,
    )


def parse_response(response: Response) -> object:
    """提取 Telegram API 的返回值，保留 NoneBot Hook 处理前的原始数据。"""
    if not response.content:
        raise ValueError("Empty response")
    if 200 <= response.status_code < 300:
        return json.loads(response.content)["result"]
    if 400 <= response.status_code < 404:
        raise ActionFailed(json.loads(response.content)["description"])
    if response.status_code == 404:
        raise ApiNotAvailable
    raise NetworkError(f"Received unexpected {response.status_code} {response.content}")
