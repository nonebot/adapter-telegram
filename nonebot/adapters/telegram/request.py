import json
from collections.abc import Mapping

from pydantic import JsonValue
from pydantic_core import to_json, to_jsonable_python

from nonebot.utils import UNSET
from nonebot.drivers import DEFAULT_TIMEOUT, Request, Timeout, Response

from .config import BotConfig
from .upload import Uploads, read_file, is_input_file
from .exception import ActionFailed, NetworkError, ApiNotAvailable


async def build_request(
    config: BotConfig,
    api: str,
    data: Mapping[str, object],
    *,
    proxy: str | None,
) -> Request:
    """构造 Telegram Bot API 请求。"""
    test = "/test" if config.is_test else ""
    url = f"{config.api_server}bot{config.token}{test}/{api}"
    timeout = UNSET
    if api == "getUpdates":
        wait = data.get("timeout")
        if isinstance(wait, int | float) and not isinstance(wait, bool):
            # HTTP 读取超时需要覆盖 Telegram 服务端的长轮询等待时间。
            timeout = Timeout(
                total=DEFAULT_TIMEOUT.total,
                connect=DEFAULT_TIMEOUT.connect,
                read=wait + 5.0,
            )

    params: dict[str, JsonValue] = {}
    uploads = Uploads()
    for key, value in data.items():
        if value is None:
            continue
        if is_input_file(value):
            uploads[key] = value
        else:
            params[key] = to_jsonable_python(
                value, by_alias=True, exclude_none=True, context=uploads
            )

    if not uploads:
        return Request("POST", url, json=params, timeout=timeout, proxy=proxy)

    # 模型序列化时也可能产生附件，收集完毕后再编码表单字段。
    for key, value in params.items():
        if not isinstance(value, str):
            params[key] = to_json(value).decode()
    return Request(
        "POST",
        url,
        data=params,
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
