from typing_extensions import override

from .. import model
from .base import Event, ChatTarget, GuestTarget
from ..message import Message


class _ChatMessageEvent(Event, model.Message):
    @property
    @override
    def _sender(self) -> model.User | None:
        return self.from_

    @override
    def get_target(self) -> ChatTarget | GuestTarget | None:
        if self.guest_query_id:
            return GuestTarget(self.guest_query_id)
        return ChatTarget.from_message(self)

    @override
    def get_session_id(self) -> str:
        session = ChatTarget.from_message(self).session_id(
            self.chat.type, self.from_, self.sender_chat
        )
        return f"guest_{session}" if self.guest_query_id else session


class _MessageEvent(_ChatMessageEvent):
    message: Message
    original_message: Message

    @classmethod
    @override
    def parse_event(cls, obj: dict) -> Event:
        event = cls.from_message(model.Message.model_validate(obj))
        event._keep_extra(obj)
        return event

    @classmethod
    def from_message(cls, source: model.Message) -> Event:
        from .notice import ServiceMessageEvent

        for key in source.model_fields_set:
            service = ServiceMessageEvent._service_events.get(key)
            if service is not None and vars(source)[key] is not None:
                return service._from_payload(source)

        if cls in (MessageEvent, EditedMessageEvent):
            chat_type = source.chat.type
            if chat_type in ("group", "supergroup"):
                chat_type = "forum_topic" if source.is_topic_message else "group"
            cls = _MESSAGE_EVENTS[chat_type][cls is EditedMessageEvent]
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


class MessageEvent(_MessageEvent):
    _update_field = "message"
    _type = _name = "message"
    _tome: bool = False

    @override
    def is_tome(self) -> bool:
        return self._tome or self.chat.type == "private"


class PrivateMessageEvent(MessageEvent):
    _name = "message.private"


class GroupMessageEvent(MessageEvent):
    _name = "message.group"


class ForumTopicMessageEvent(GroupMessageEvent):
    _name = "message.group.forum_topic"


class ChannelPostEvent(MessageEvent):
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


class EditedMessageEvent(_MessageEvent):
    _update_field = "edited_message"
    _type = "edit_message"
    _name = "edited_message"


class PrivateEditedMessageEvent(EditedMessageEvent):
    _name = "edited_message.private"


class GroupEditedMessageEvent(EditedMessageEvent):
    _name = "edited_message.group"


class ForumTopicEditedMessageEvent(GroupEditedMessageEvent):
    _name = "edited_message.group.forum_topic"


class EditedChannelPostEvent(EditedMessageEvent):
    _update_field = "edited_channel_post"
    _name = "edited_message.channel_post"


class EditedBusinessMessageEvent(EditedMessageEvent):
    _update_field = "edited_business_message"
    _name = "edited_message.business"


_MESSAGE_EVENTS = {
    "private": (PrivateMessageEvent, PrivateEditedMessageEvent),
    "group": (GroupMessageEvent, GroupEditedMessageEvent),
    "forum_topic": (ForumTopicMessageEvent, ForumTopicEditedMessageEvent),
    "channel": (ChannelPostEvent, EditedChannelPostEvent),
}
