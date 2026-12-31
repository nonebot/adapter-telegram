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

    def __init__(
        self,
        description: str | None = None,
        *,
        error_code: int | None = None,
        parameters: ResponseParameters | None = None,
    ):
        super().__init__()
        self.description = description
        self.error_code = error_code
        self.parameters = parameters

    @property
    def retry_after(self) -> int | None:
        """触发限流后，Telegram 要求等待的秒数。"""
        return self.parameters.retry_after if self.parameters else None

    @property
    def migrate_to_chat_id(self) -> int | None:
        """群组升级为超级群后的新聊天 ID。"""
        return self.parameters.migrate_to_chat_id if self.parameters else None

    def __repr__(self) -> str:
        code = f" {self.error_code}" if self.error_code is not None else ""
        description = f" {self.description}" if self.description else ""
        return f"<{type(self).__name__}{code}{description}>"


class ActionFailed(BaseActionFailed, ApiError):
    """Telegram 已响应请求，操作失败。"""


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
