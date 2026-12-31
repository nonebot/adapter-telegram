from typing_extensions import override

from .. import model
from .base import Event, ChatTarget
from ..message import Message


class InlineEvent(Event):
    _type = _name = "inline"

    @override
    def is_tome(self) -> bool:
        return True


class InlineQueryEvent(InlineEvent, model.InlineQuery):
    _update_field = "inline_query"
    _name = "inline.query"

    @override
    def get_user(self) -> model.User:
        return self.from_

    @override
    def get_message(self) -> Message:
        return Message(self.query)


class ChosenInlineResultEvent(InlineEvent, model.ChosenInlineResult):
    _update_field = "chosen_inline_result"
    _name = "inline.chosen_result"

    @override
    def get_user(self) -> model.User:
        return self.from_

    @override
    def get_message(self) -> Message:
        return Message(self.query)


class CallbackQueryEvent(InlineEvent, model.CallbackQuery):
    _update_field = "callback_query"
    _name = "inline.callback_query"

    @override
    def get_user(self) -> model.User:
        return self.from_

    @property
    def chat(self) -> model.Chat | None:
        return self.message.chat if self.message else None

    @property
    def is_topic_message(self) -> bool:
        return isinstance(self.message, model.Message) and bool(
            self.message.is_topic_message
        )

    @property
    def message_thread_id(self) -> int | None:
        if isinstance(self.message, model.Message):
            return self.message.message_thread_id
        return None

    @property
    def direct_messages_topic(self) -> model.DirectMessagesTopic | None:
        if isinstance(self.message, model.Message):
            return self.message.direct_messages_topic
        return None

    @property
    def business_connection_id(self) -> str | None:
        if isinstance(self.message, model.Message):
            return self.message.business_connection_id
        return None

    @override
    def get_target(self) -> ChatTarget | None:
        return ChatTarget.from_message(self.message) if self.message else None

    @override
    def get_session_id(self) -> str:
        if self.message:
            return ChatTarget.from_message(self.message).session_id(
                self.message.chat.type, self.from_
            )
        return f"inline_{self.chat_instance}_{self.from_.id}"

    @override
    def get_message(self) -> Message:
        return Message(self.data or self.game_short_name or "")


class WidgetQueryEvent(InlineEvent, model.WidgetQuery):
    _update_field = "widget_query"
    _name = "inline.widget_query"

    @override
    def get_user(self) -> model.User:
        return self.from_

    @override
    def get_target(self) -> ChatTarget | None:
        return ChatTarget(self.chat.id) if self.chat else None

    @override
    def get_session_id(self) -> str:
        if self.chat:
            return ChatTarget(self.chat.id).session_id(self.chat.type, self.from_)
        return f"inline_{self.chat_instance}_{self.from_.id}"

    @override
    def get_message(self) -> Message:
        return Message(self.data)


class SharedWidgetQueryEvent(InlineEvent, model.SharedWidgetQuery):
    _update_field = "shared_widget_query"
    _name = "inline.shared_widget_query"

    @override
    def get_user(self) -> model.User:
        return self.from_

    @override
    def get_message(self) -> Message:
        return Message(self.data)
