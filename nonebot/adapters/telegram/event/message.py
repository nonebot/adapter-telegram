from typing import Literal, ClassVar
from typing_extensions import override

from .. import model
from .base import Event, ChatTarget, GuestTarget
from .notice import ServiceMessageEvent
from ..message import Message

ChatKind = Literal["private", "group", "forum_topic", "channel"]


class BaseMessageEvent(Event, model.Message):
    """新消息和编辑消息的共同基类。"""

    message: Message
    original_message: Message
    chat_kind: ClassVar[ChatKind | None] = None
    _subtypes: ClassVar[dict[ChatKind, type["BaseMessageEvent"]]]

    @classmethod
    @override
    def __pydantic_init_subclass__(cls, **kwargs: object) -> None:
        super().__pydantic_init_subclass__(**kwargs)
        if "chat_kind" in vars(cls) and cls.chat_kind is not None:
            cls._subtypes[cls.chat_kind] = cls

    @override
    def get_user(self) -> model.User | None:
        return self.from_

    @override
    def get_target(self) -> ChatTarget | GuestTarget | None:
        if self.guest_query_id:
            return GuestTarget(self.guest_query_id)
        return ChatTarget.from_message(self)

    @override
    def get_session_id(self) -> str:
        return ChatTarget.message_session_id(self)

    @classmethod
    @override
    def parse_event(cls, obj: dict) -> Event:
        event = cls.from_message(model.Message.model_validate(obj))
        event._keep_extra(obj)
        return event

    @classmethod
    def from_message(cls, source: model.Message) -> Event:
        for key in source.model_fields_set:
            service = ServiceMessageEvent._service_events.get(key)
            if service is not None and vars(source)[key] is not None:
                return service._from_payload(source)

        # 只有声明了子类表的消息入口需要分发，业务消息等已有明确类型。
        if "_subtypes" in vars(cls):
            chat_kind = source.chat.type
            if chat_kind in ("group", "supergroup"):
                chat_kind = "forum_topic" if source.is_topic_message else "group"
            cls = cls._subtypes[chat_kind]
        original = Message.from_telegram(source)
        return cls._from_payload(
            source, message=original.copy(), original_message=original
        )

    @override
    def get_message(self) -> Message:
        return self.message

    @override
    def get_event_description(self) -> str:
        sender = f" from {self.from_.id}" if self.from_ else ""
        return (
            f"{self._name} {self.message_id}{sender} @[Chat {self.chat.id}]: "
            + self.get_message_description()
        )


class MessageEvent(BaseMessageEvent):
    _update_field = "message"
    _subtypes: ClassVar[dict[ChatKind, type[BaseMessageEvent]]] = {}
    _type = _name = "message"
    _tome: bool = False

    @override
    def is_tome(self) -> bool:
        return self._tome or self.chat.type == "private"


class PrivateMessageEvent(MessageEvent):
    chat_kind = "private"
    _name = "message.private"


class GroupMessageEvent(MessageEvent):
    chat_kind = "group"
    _name = "message.group"


class ForumTopicMessageEvent(GroupMessageEvent):
    chat_kind = "forum_topic"
    _name = "message.group.forum_topic"


class ChannelPostEvent(MessageEvent):
    chat_kind = "channel"
    _update_field = "channel_post"
    _name = "message.channel_post"


class BusinessMessageEvent(MessageEvent):
    _update_field = "business_message"
    _name = "message.business"


class GuestMessageEvent(MessageEvent):
    _update_field = "guest_message"
    _name = "message.guest"

    @override
    def is_tome(self) -> bool:
        return True

    @override
    def get_target(self) -> GuestTarget | None:
        return GuestTarget(self.guest_query_id) if self.guest_query_id else None


class EditedMessageEvent(BaseMessageEvent):
    _update_field = "edited_message"
    _subtypes: ClassVar[dict[ChatKind, type[BaseMessageEvent]]] = {}
    _type = "edit_message"
    _name = "edited_message"


class PrivateEditedMessageEvent(EditedMessageEvent):
    chat_kind = "private"
    _name = "edited_message.private"


class GroupEditedMessageEvent(EditedMessageEvent):
    chat_kind = "group"
    _name = "edited_message.group"


class ForumTopicEditedMessageEvent(GroupEditedMessageEvent):
    chat_kind = "forum_topic"
    _name = "edited_message.group.forum_topic"


class EditedChannelPostEvent(EditedMessageEvent):
    chat_kind = "channel"
    _update_field = "edited_channel_post"
    _name = "edited_message.channel_post"


class EditedBusinessMessageEvent(EditedMessageEvent):
    _update_field = "edited_business_message"
    _name = "edited_message.business"
