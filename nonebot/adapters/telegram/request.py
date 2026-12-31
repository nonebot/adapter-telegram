from typing import Literal, Annotated
from collections.abc import Mapping

from pydantic import Field, BaseModel, JsonValue, TypeAdapter, ValidationError
from pydantic_core import to_json, to_jsonable_python

from nonebot.utils import UNSET
from nonebot.drivers import DEFAULT_TIMEOUT, Request, Timeout, Response

from . import exception
from .model import ResponseParameters
from .config import BotConfig
from .upload import Uploads, read_file, is_input_file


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


class ApiSuccess(BaseModel):
    ok: Literal[True]
    result: object


class ApiFailure(BaseModel):
    ok: Literal[False]
    error_code: int | None = None
    description: str | None = None
    parameters: ResponseParameters | None = None

    def to_exception(self, status: int) -> exception.ApiError:
        code = self.error_code if self.error_code is not None else status
        error: exception.ApiError
        match code, self.parameters:
            case _ if status == 404 or code == 404:
                error = exception.ApiNotAvailable(self.description)
            case _, ResponseParameters(retry_after=int() as seconds):
                error = exception.RetryAfter(self.description, retry_after=seconds)
            case _, ResponseParameters(migrate_to_chat_id=int() as chat_id):
                error = exception.ChatMigrated(
                    self.description, migrate_to_chat_id=chat_id
                )
            case 400, _:
                error = exception.BadRequest(self.description)
            case 401, _:
                error = exception.Unauthorized(self.description)
            case 403, _:
                error = exception.Forbidden(self.description)
            case 409, _:
                error = exception.Conflict(self.description)
            case 429, _:
                error = exception.TooManyRequests(self.description)
            case _ if 500 <= code < 600:
                error = exception.ServerError(self.description)
            case _:
                error = exception.ActionFailed(self.description)
        error.error_code = self.error_code
        error.parameters = self.parameters
        return error


_response = TypeAdapter(Annotated[ApiSuccess | ApiFailure, Field(discriminator="ok")])


def parse_response(response: Response) -> object:
    """解析 Telegram 响应外层，保留原始 result 供 NoneBot Hook 使用。"""
    status = response.status_code
    try:
        body = _response.validate_json(response.content or b"")
    except ValidationError as exc:
        if status == 404:
            raise exception.ApiNotAvailable from exc
        raise exception.NetworkError(
            "Invalid Telegram response", status_code=status
        ) from exc

    if isinstance(body, ApiFailure):
        raise body.to_exception(status)
    if not 200 <= status < 300:
        raise exception.NetworkError("Unexpected HTTP status", status_code=status)
    return body.result
