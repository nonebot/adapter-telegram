from nonebot.exception import ActionFailed as BaseActionFailed
from nonebot.exception import NetworkError as BaseNetworkError
from nonebot.exception import NoLogException as BaseNoLogException
from nonebot.exception import ApiNotAvailable as BaseApiNotAvailable
from nonebot.exception import AdapterException

from .model import ResponseParameters


class TelegramAdapterException(AdapterException):
    def __init__(self):
        super().__init__("Telegram")


class NoLogException(BaseNoLogException, TelegramAdapterException):
    pass


class ApiError(TelegramAdapterException):
    """Telegram API 调用失败，保留服务端提供的错误信息。"""

    def __init__(self, description: str | None = None):
        super().__init__()
        self.description = description
        self.error_code: int | None = None
        self.parameters: ResponseParameters | None = None

    def __repr__(self) -> str:
        code = f" {self.error_code}" if self.error_code is not None else ""
        description = f" {self.description}" if self.description else ""
        return f"<{type(self).__name__}{code}{description}>"


class ActionFailed(BaseActionFailed, ApiError):
    """Telegram 已响应请求，操作失败。"""


class BadRequest(ActionFailed):
    """请求无效（400）。"""


class ChatMigrated(BadRequest):
    """群组已升级为超级群，migrate_to_chat_id 为新聊天 ID。"""

    def __init__(self, description: str | None = None, *, migrate_to_chat_id: int):
        super().__init__(description)
        self.migrate_to_chat_id = migrate_to_chat_id


class Unauthorized(ActionFailed):
    """机器人身份验证失败（401）。"""


class Forbidden(ActionFailed):
    """机器人无权执行该操作（403）。"""


class Conflict(ActionFailed):
    """请求冲突（409），例如多个客户端同时拉取更新。"""


class TooManyRequests(ActionFailed):
    """触发 Telegram 限流（429）。"""


class RetryAfter(TooManyRequests):
    """Telegram 要求等待 retry_after 秒后重试。"""

    def __init__(self, description: str | None = None, *, retry_after: int):
        super().__init__(description)
        self.retry_after = retry_after


class ServerError(ActionFailed):
    """Telegram 服务端错误（5xx）。"""


class ApiNotAvailable(BaseApiNotAvailable, ApiError):
    """请求的 API 或发送方式不可用。"""


class NetworkError(BaseNetworkError, TelegramAdapterException):
    """HTTP 请求失败或未收到有效的 Telegram 响应。"""

    def __init__(self, msg: str | None = None, *, status_code: int | None = None):
        super().__init__()
        self.msg = msg
        self.status_code = status_code

    def __repr__(self) -> str:
        status = f" HTTP {self.status_code}" if self.status_code is not None else ""
        return f"<NetworkError{status} message={self.msg}>"
