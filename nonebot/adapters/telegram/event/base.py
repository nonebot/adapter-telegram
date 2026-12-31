from typing import Self, ClassVar
from dataclasses import dataclass
from typing_extensions import override

from pydantic import BaseModel

from nonebot.utils import escape_tag
from nonebot.adapters import Event as BaseEvent

from .. import model
from ..message import Message


@dataclass(frozen=True, slots=True)
class ChatTarget:
    """发送到指定聊天，保留原消息所在的话题及业务连接。"""

    chat_id: int
    message_thread_id: int | None = None
    direct_messages_topic_id: int | None = None
    business_connection_id: str | None = None

    @classmethod
    def from_message(cls, message: model.MaybeInaccessibleMessage) -> Self:
        if isinstance(message, model.InaccessibleMessage):
            return cls(message.chat.id)
        topic = message.direct_messages_topic
        # 普通群聊回复也可能带有 thread ID，只有话题才需要沿用它。
        thread = None
        if topic is None and (
            message.chat.type == "private" or message.is_topic_message
        ):
            thread = message.message_thread_id
        return cls(
            message.chat.id,
            message_thread_id=thread,
            direct_messages_topic_id=topic.topic_id if topic else None,
            business_connection_id=message.business_connection_id,
        )

    @classmethod
    def message_session_id(cls, message: model.Message) -> str:
        """访客消息按原聊天和发送方划分会话，回复时才使用访客查询 ID。"""
        session = cls.from_message(message).session_id(
            message.chat.type, message.from_, message.sender_chat
        )
        return f"guest_{session}" if message.guest_query_id else session

    def session_id(
        self,
        chat_type: str,
        user: model.User | None,
        actor_chat: model.Chat | None = None,
    ) -> str:
        if chat_type == "supergroup":
            chat_type = "group"
        session = f"{chat_type}_{self.chat_id}"
        if self.business_connection_id:
            session = f"business_{self.business_connection_id}_{session}"
        if self.direct_messages_topic_id is not None:
            session += f"_direct{self.direct_messages_topic_id}"
        elif self.message_thread_id is not None:
            session += f"_thread{self.message_thread_id}"
        if chat_type == "group":
            if actor_chat:
                return f"{session}_chat{actor_chat.id}"
            if user:
                session += f"_{user.id}"
        return session


@dataclass(frozen=True, slots=True)
class GuestTarget:
    """通过 answerGuestQuery 回复访客消息。"""

    guest_query_id: str


class Event(BaseEvent):
    telegram_model: model.Update | None = None
    _type: ClassVar[str]
    _name: ClassVar[str]
    _update_field: ClassVar[str]
    _update_events: ClassVar[dict[str, type["Event"]]] = {}

    @classmethod
    @override
    def __pydantic_init_subclass__(cls, **kwargs: object) -> None:
        super().__pydantic_init_subclass__(**kwargs)
        # 只注册本类声明的字段，避免私聊、群聊等子类覆盖 message 路由。
        if "_update_field" in vars(cls):
            cls._update_events[cls._update_field] = cls

    @staticmethod
    def from_update(update: model.Update | dict[str, object]) -> "Event":
        """直接使用轮询返回的 Update，或校验 Webhook 收到的字典。"""
        from .message import BaseMessageEvent

        raw = None
        if isinstance(update, dict):
            raw = update
            update = model.Update.model_validate(raw)
        for key in update.model_fields_set:
            event_type = Event._update_events.get(key)
            if event_type is None:
                continue
            payload = vars(update)[key]
            if payload is None:
                continue
            if issubclass(event_type, BaseMessageEvent):
                event = event_type.from_message(payload)
            else:
                event = event_type._from_payload(payload)
            if raw is not None:
                event._keep_extra(raw[key])
            event.telegram_model = update
            return event
        raise ValueError("Update has no supported event")

    @classmethod
    def _from_payload(cls, payload: BaseModel, **messages: Message) -> Self:
        # 事件继承对应的 Telegram 模型，复用已校验的字段及嵌套对象。
        return cls.model_construct(
            _fields_set=payload.model_fields_set.union(messages),
            **vars(payload),
            **messages,
        )

    def _keep_extra(self, raw: object) -> None:
        # NoneBot 允许扩展字段，保留协议模型未收录的字段，如旧版 forward_from。
        if not isinstance(raw, dict) or self.model_extra is None:
            return
        fields = type(self).model_fields
        extra = raw.keys() - fields.keys()
        extra.difference_update(fields[k].alias for k in self.model_fields_set)
        self.model_extra.update((k, raw[k]) for k in extra)
        self.model_fields_set.update(extra)

    @classmethod
    def parse_event(cls, obj: dict) -> "Event":
        if cls is Event:
            return cls.from_update(obj)
        return cls.model_validate(obj)

    def get_target(self) -> ChatTarget | GuestTarget | None:
        """返回 bot.send 使用的回复目标。"""
        return None

    @override
    def get_type(self) -> str:
        return self._type

    @override
    def get_event_name(self) -> str:
        return self._name

    @override
    def get_event_description(self) -> str:
        target = self.get_target()
        if isinstance(target, ChatTarget):
            return f"{self.get_event_name()} @[Chat {target.chat_id}]"
        return self.get_event_name()

    def get_user(self) -> model.User | None:
        """返回触发事件的 Telegram 用户。以聊天身份操作等场景可能没有用户。"""
        return None

    @override
    def get_user_id(self) -> str:
        if user := self.get_user():
            return str(user.id)
        raise ValueError("Event has no user!")

    @override
    def get_session_id(self) -> str:
        return f"{self._type}_{self.get_user_id()}"

    @override
    def get_message(self) -> Message:
        raise ValueError("Event has no message!")

    @override
    def is_tome(self) -> bool:
        return False

    def get_message_description(self) -> str:
        parts = []
        for segment in self.get_message():
            text = escape_tag(repr(segment))
            parts.append(text if segment.type == "text" else f"<le>{text}</le>")
        return "".join(parts)
