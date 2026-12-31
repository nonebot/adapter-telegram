import json
from typing import Annotated
from collections.abc import Mapping
from typing_extensions import TypeAliasType

from pydantic import (
    JsonValue,
    TypeAdapter,
    WrapSerializer,
    SerializationInfo,
    SerializerFunctionWrapHandler,
)
from pydantic_core import to_json

from nonebot.utils import UNSET
from nonebot.drivers import DEFAULT_TIMEOUT, Request, Timeout, Response

from .config import BotConfig
from .upload import Uploads, read_file, is_input_file, serialize_file
from .exception import ActionFailed, NetworkError, ApiNotAvailable


def _serialize_param(
    value: object, handler: SerializerFunctionWrapHandler, info: SerializationInfo
) -> object:
    if isinstance(value, dict):
        # exclude_none 仅作用于模型字段，原始字典也沿用相同规则。
        return handler({k: v for k, v in value.items() if v is not None})
    return serialize_file(value, handler, info)


# call_api 允许原始字典、列表和 Telegram 模型混用。
_Param = TypeAliasType(
    "_Param",
    Annotated[
        dict[str, "_Param"] | list["_Param"] | object,
        WrapSerializer(_serialize_param),
    ],
)
# Pydantic 2.7 通过底层 serializer 传入 context。
_param_serializer = TypeAdapter(_Param).serializer


def encode_params(
    data: Mapping[str, object],
) -> tuple[dict[str, JsonValue], Uploads]:
    params: dict[str, JsonValue] = {}
    uploads = Uploads()
    for key, value in data.items():
        if value is None:
            continue
        if is_input_file(value):
            uploads[key] = value
        else:
            params[key] = _param_serializer.to_python(
                value, mode="json", by_alias=True, exclude_none=True, context=uploads
            )

    # 嵌套附件也会触发 multipart，遍历完所有参数后再编码表单字段。
    if uploads:
        for key, param in params.items():
            if not isinstance(param, str):
                params[key] = to_json(param).decode()
    return params, uploads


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
