from typing_extensions import override

from .. import model
from .base import Event, ChatTarget


class RequestEvent(Event):
    _type = _name = "request"


class ChatJoinRequestEvent(RequestEvent, model.ChatJoinRequest):
    _update_field = "chat_join_request"
    _name = "request.chat_join"

    @override
    def get_user(self) -> model.User:
        return self.from_

    @override
    def get_target(self) -> ChatTarget:
        return ChatTarget(self.chat.id)

    @override
    def get_session_id(self) -> str:
        return self.get_target().session_id(self.chat.type, self.from_)


class ShippingQueryEvent(RequestEvent, model.ShippingQuery):
    _update_field = "shipping_query"
    _name = "request.shipping_query"

    @override
    def get_user(self) -> model.User:
        return self.from_


class PreCheckoutQueryEvent(RequestEvent, model.PreCheckoutQuery):
    _update_field = "pre_checkout_query"
    _name = "request.pre_checkout_query"

    @override
    def get_user(self) -> model.User:
        return self.from_
