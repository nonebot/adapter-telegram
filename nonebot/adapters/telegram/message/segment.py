from typing import TYPE_CHECKING, Any, Self, ClassVar
from collections.abc import Iterable
from typing_extensions import override

from nonebot.adapters import MessageSegment as BaseMessageSegment

if TYPE_CHECKING:
    from .message import Message


class MessageSegment(BaseMessageSegment["Message"]):
    """Telegram 消息段。具体类型用构造函数声明自己的参数。"""

    _types: ClassVar[dict[str, type["MessageSegment"]]] = {}

    def __init_subclass__(cls) -> None:
        super().__init_subclass__()
        if "type" in vars(cls):
            cls._types[cls.type] = cls

    @property
    def data(self) -> dict[str, Any]:
        # type 是类属性，实例字段本身就是 NoneBot 读写的 data。
        return vars(self)

    @classmethod
    @override
    def _validate(cls, value: object) -> Self:
        if isinstance(value, cls):
            return value
        if not isinstance(value, dict) or "type" not in value:
            raise ValueError(f"Expected a {cls.__name__} or a segment dictionary")
        segment = cls._types.get(value["type"])
        if segment is None or not issubclass(segment, cls):
            raise ValueError(f"Unknown {cls.__name__} type: {value.get('type')}")
        return segment(**value.get("data", {}))

    @classmethod
    @override
    def get_message_class(cls) -> type["Message"]:
        from .message import Message

        return Message

    @override
    def __add__(
        self, other: "str | MessageSegment | Iterable[MessageSegment]"
    ) -> "Message":
        return self.get_message_class()(self) + other

    @override
    def __radd__(
        self, other: "str | MessageSegment | Iterable[MessageSegment]"
    ) -> "Message":
        return self.get_message_class()(other) + self

    @override
    def __str__(self) -> str:
        return ""

    def __repr__(self) -> str:
        params = ", ".join(
            f"{key}=<file {value[0]}>"
            if isinstance(value, tuple)
            else f"{key}={'<bytes>' if isinstance(value, bytes) else value}"
            for key, value in self.data.items()
            if value is not None
        )
        return f"[{self.type}{':' if params else ''}{params}]"

    @override
    def is_text(self) -> bool:
        return False

    def send_params(self) -> dict[str, object]:
        return {key: value for key, value in self.data.items() if value is not None}
