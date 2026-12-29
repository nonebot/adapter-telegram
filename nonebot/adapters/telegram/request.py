import json
from pathlib import Path
from collections.abc import Mapping

import anyio
from pydantic import BaseModel
from pydantic_core import to_json

from nonebot.utils import UNSET
from nonebot.drivers import DEFAULT_TIMEOUT, Request, Timeout, Response
from nonebot.internal.driver import FileTypes

from .config import BotConfig
from .exception import ActionFailed, NetworkError, ApiNotAvailable


async def build_request(
    config: BotConfig,
    api: str,
    data: Mapping[str, object],
    *,
    proxy: str | None,
) -> Request:
    """构造 Telegram 请求，嵌套媒体通过 attach:// 引用同一请求中的附件。"""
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

    files: dict[str, FileTypes] = {}

    async def encode(value: object, field: str | None = None) -> object:
        if isinstance(value, BaseModel):
            value = value.model_dump(by_alias=True, exclude_none=True)
        if isinstance(value, dict):
            return {k: await encode(v) for k, v in value.items() if v is not None}
        if isinstance(value, list):
            return [await encode(item) for item in value]

        match value:
            case Path():
                name = value.name
                content = await anyio.Path(value).read_bytes()
            case bytes():
                name, content = None, value
            case (str(name), bytes(content)):
                pass
            case _:
                return value

        # multipart 字段名与文件名分开，允许多个同名附件。
        part = field or f"upload{len(files)}"
        if name is None:
            name = part + (".gif" if content.startswith((b"GIF87a", b"GIF89a")) else "")
        files[part] = (name, content)
        return None if field else f"attach://{part}"

    params: dict[str, str] = {}
    for key, value in data.items():
        if value is None:
            continue
        encoded = await encode(value, key)
        if encoded is not None:
            params[key] = (
                encoded if isinstance(encoded, str) else to_json(encoded).decode()
            )

    return Request(
        "POST",
        f"{config.api_server}bot{config.token}{test}/{method}",
        data=params if files else None,
        json=None if files else params,
        files=files,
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
