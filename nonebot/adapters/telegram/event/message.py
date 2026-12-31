from typing import ClassVar
from typing_extensions import override

from .. import model
from .base import Event, ChatTarget, GuestTarget
from .notice import ServiceMessageEvent
from ..message import Message


class BaseMessageEvent(Event, model.Message):
    """新消息和编辑消息的共同基类。"""

    message: Message
    original_message: Message
    _subtypes: ClassVar[dict[type["BaseMessageEvent"], type["BaseMessageEvent"]]]

    @classmethod
    @override
    def __pydantic_init_subclass__(cls, **kwargs: object) -> None:
        super().__pydantic_init_subclass__(**kwargs)
        # 组合事件的两个直接基类分别是聊天场景和消息行为。
        if len(cls.__bases__) == 2:
            scene, action = cls.__bases__
            if issubclass(scene, BaseMessageEvent) and issubclass(
                action, BaseMessageEvent
            ):
                action._subtypes[scene] = cls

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
            match source.chat.type:
                case "private":
                    scene = PrivateChatEvent
                case "group" | "supergroup":
                    scene = (
                        ForumTopicEvent if source.is_topic_message else GroupChatEvent
                    )
                case "channel":
                    scene = ChannelEvent
            cls = cls._subtypes[scene]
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


class PrivateChatEvent(BaseMessageEvent):
    """私聊中的新消息和编辑消息。"""


class GroupChatEvent(BaseMessageEvent):
    """群聊中的新消息和编辑消息，包括论坛话题。"""


class ForumTopicEvent(GroupChatEvent):
    """群内论坛话题中的新消息和编辑消息。"""


class ChannelEvent(BaseMessageEvent):
    """频道中的新消息和编辑消息。"""


class MessageEvent(BaseMessageEvent):
    _update_field = "message"
    _subtypes: ClassVar[dict[type[BaseMessageEvent], type[BaseMessageEvent]]] = {}
    _type = _name = "message"
    _tome: bool = False

    @override
    def is_tome(self) -> bool:
        return self._tome or self.chat.type == "private"


class PrivateMessageEvent(PrivateChatEvent, MessageEvent):
    _name = "message.private"


class GroupMessageEvent(GroupChatEvent, MessageEvent):
    _name = "message.group"


class ForumTopicMessageEvent(ForumTopicEvent, GroupMessageEvent):
    _name = "message.group.forum_topic"


class ChannelPostEvent(ChannelEvent, MessageEvent):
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
    _subtypes: ClassVar[dict[type[BaseMessageEvent], type[BaseMessageEvent]]] = {}
    _type = "edit_message"
    _name = "edited_message"


class PrivateEditedMessageEvent(PrivateChatEvent, EditedMessageEvent):
    _name = "edited_message.private"


class GroupEditedMessageEvent(GroupChatEvent, EditedMessageEvent):
    _name = "edited_message.group"


class ForumTopicEditedMessageEvent(ForumTopicEvent, GroupEditedMessageEvent):
    _name = "edited_message.group.forum_topic"


class EditedChannelPostEvent(ChannelEvent, EditedMessageEvent):
    _update_field = "edited_channel_post"
    _name = "edited_message.channel_post"


class EditedBusinessMessageEvent(EditedMessageEvent):
    _update_field = "edited_business_message"
    _name = "edited_message.business"
