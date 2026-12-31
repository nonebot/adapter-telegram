from typing_extensions import override

from .. import model
from .base import Event, ChatTarget, _FromUserEvent


class RequestEvent(Event):
    _type = _name = "request"


class ChatJoinRequestEvent(_FromUserEvent, RequestEvent, model.ChatJoinRequest):
    _update_field = "chat_join_request"
    _name = "request.chat_join"

    @override
    def get_target(self) -> ChatTarget:
        return ChatTarget(self.chat.id)

    @override
    def get_session_id(self) -> str:
        return self.get_target().session_id(self.chat.type, self.from_)


class ShippingQueryEvent(_FromUserEvent, RequestEvent, model.ShippingQuery):
    _update_field = "shipping_query"
    _name = "request.shipping_query"


class PreCheckoutQueryEvent(_FromUserEvent, RequestEvent, model.PreCheckoutQuery):
    _update_field = "pre_checkout_query"
    _name = "request.pre_checkout_query"
