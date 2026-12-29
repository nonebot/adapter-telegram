from typing import ClassVar, Protocol, runtime_checkable
from typing_extensions import override

from nonebot.utils import escape_tag
from nonebot.adapters import Event as BaseEvent

from . import model
from .message import Message


@runtime_checkable
class EventWithChat(Protocol):
    @property
    def chat(self) -> model.Chat | None: ...


class Event(BaseEvent):
    telegram_model: model.Update | None = None
    _type: ClassVar[str]
    _name: ClassVar[str]

    @classmethod
    def parse_event(cls, obj: dict) -> "Event":
        if cls is not Event:
            return cls.model_validate(obj)

        update = model.Update.model_validate(obj)
        for key, payload in obj.items():
            if key in _UPDATE_EVENTS and payload is not None:
                event_type = _UPDATE_EVENTS[key]
                if issubclass(event_type, _MessageEvent):
                    event = event_type.parse_event(payload, source=getattr(update, key))
                else:
                    event = event_type.parse_event(payload)
                event.telegram_model = update
                return event
        raise ValueError("Update has no supported event")

    @override
    def get_type(self) -> str:
        return self._type

    @override
    def get_event_name(self) -> str:
        return self._name

    @override
    def get_event_description(self) -> str:
        chat = getattr(self, "chat", None)
        return self.get_event_name() + (f" @[Chat {chat.id}]" if chat else "")

    @property
    def _sender(self) -> model.User | None:
        return getattr(self, "from_", None) or getattr(self, "user", None)

    @override
    def get_user_id(self) -> str:
        if sender := self._sender:
            return str(sender.id)
        raise ValueError("Event has no user!")

    @override
    def get_session_id(self) -> str:
        chat = getattr(self, "chat", None)
        if chat is None:
            if instance := getattr(self, "chat_instance", None):
                return f"inline_{instance}_{self.get_user_id()}"
            return f"{self._type}_{self.get_user_id()}"

        chat_type = "group" if chat.type == "supergroup" else chat.type
        session = f"{chat_type}_{chat.id}"
        if connection := getattr(self, "business_connection_id", None):
            session = f"business_{connection}_{session}"
        if getattr(self, "guest_query_id", None):
            session = f"guest_{session}"
        if topic := getattr(self, "direct_messages_topic", None):
            session += f"_direct{topic.topic_id}"
        elif (thread := getattr(self, "message_thread_id", None)) is not None and (
            chat.type == "private" or getattr(self, "is_topic_message", False)
        ):
            session += f"_thread{thread}"
        if chat_type == "group":
            if actor := getattr(self, "actor_chat", None) or getattr(
                self, "sender_chat", None
            ):
                return f"{session}_chat{actor.id}"
            if sender := self._sender:
                session += f"_{sender.id}"
        return session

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


class _MessageEvent(Event, model.Message):
    message: Message
    original_message: Message

    @classmethod
    def parse_event(cls, obj: dict, *, source: model.Message | None = None) -> Event:
        for key, value in obj.items():
            if key in _SERVICE_EVENTS and value is not None:
                return _SERVICE_EVENTS[key].model_validate(obj)

        if cls in (MessageEvent, EditedMessageEvent):
            chat_type = obj["chat"]["type"]
            if chat_type == "supergroup":
                chat_type = "group"
            if chat_type == "group" and obj.get("is_topic_message"):
                chat_type = "forum_topic"
            cls = _MESSAGE_EVENTS[chat_type][cls is EditedMessageEvent]
        original = (
            Message.from_telegram(source) if source else Message.model_validate(obj)
        )
        return cls.model_validate(
            {**obj, "message": original.copy(), "original_message": original}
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
    _name = "message.channel_post"


class BusinessMessageEvent(MessageEvent):
    _name = "message.business"


class GuestMessageEvent(MessageEvent):
    _name = "message.guest"

    @override
    def is_tome(self) -> bool:
        return True


class EditedMessageEvent(_MessageEvent):
    _type = "edit_message"
    _name = "edited_message"


class PrivateEditedMessageEvent(EditedMessageEvent):
    _name = "edited_message.private"


class GroupEditedMessageEvent(EditedMessageEvent):
    _name = "edited_message.group"


class ForumTopicEditedMessageEvent(GroupEditedMessageEvent):
    _name = "edited_message.group.forum_topic"


class EditedChannelPostEvent(EditedMessageEvent):
    _name = "edited_message.channel_post"


class EditedBusinessMessageEvent(EditedMessageEvent):
    _name = "edited_message.business"


_MESSAGE_EVENTS = {
    "private": (PrivateMessageEvent, PrivateEditedMessageEvent),
    "group": (GroupMessageEvent, GroupEditedMessageEvent),
    "forum_topic": (ForumTopicMessageEvent, ForumTopicEditedMessageEvent),
    "channel": (ChannelPostEvent, EditedChannelPostEvent),
}


class NoticeEvent(Event):
    _type = _name = "notice"


class ServiceMessageEvent(NoticeEvent, model.Message):
    service_type: ClassVar[str]

    @override
    def get_event_name(self) -> str:
        return self._name if self._name != "notice" else f"notice.{self.service_type}"


class PinnedMessageEvent(ServiceMessageEvent):
    service_type = "pinned_message"

    @override
    def get_message(self) -> Message:
        if isinstance(self.pinned_message, model.Message) and self.pinned_message.date:
            return Message.from_telegram(self.pinned_message)
        return super().get_message()


class NewChatMemberEvent(ServiceMessageEvent):
    service_type = "new_chat_members"
    _name = "notice.chat_member.new"


class LeftChatMemberEvent(ServiceMessageEvent):
    service_type = "left_chat_member"
    _name = "notice.chat_member.left"


class NewChatTitleEvent(ServiceMessageEvent):
    service_type = "new_chat_title"
    _name = "notice.chat.new_title"


class NewChatPhotoEvent(ServiceMessageEvent):
    service_type = "new_chat_photo"
    _name = "notice.chat.new_photo"


class DeleteChatPhotoEvent(ServiceMessageEvent):
    service_type = "delete_chat_photo"
    _name = "notice.chat.delete_photo"


class ForumTopicCreatedEvent(ServiceMessageEvent):
    service_type = "forum_topic_created"
    _name = "notice.forum_topic.created"


class ForumTopicEditedEvent(ServiceMessageEvent):
    service_type = "forum_topic_edited"
    _name = "notice.forum_topic.edited"


class ForumTopicClosedEvent(ServiceMessageEvent):
    service_type = "forum_topic_closed"
    _name = "notice.forum_topic.closed"


class ForumTopicReopenedEvent(ServiceMessageEvent):
    service_type = "forum_topic_reopened"
    _name = "notice.forum_topic.reopened"


class GeneralForumTopicHiddenEvent(ServiceMessageEvent):
    service_type = "general_forum_topic_hidden"
    _name = "notice.general_forum_topic.hidden"


class GeneralForumTopicUnhiddenEvent(ServiceMessageEvent):
    service_type = "general_forum_topic_unhidden"
    _name = "notice.general_forum_topic.unhidden"


class ChatOwnerLeftEvent(ServiceMessageEvent):
    service_type = "chat_owner_left"


class ChatOwnerChangedEvent(ServiceMessageEvent):
    service_type = "chat_owner_changed"


class GroupChatCreatedEvent(ServiceMessageEvent):
    service_type = "group_chat_created"


class SupergroupChatCreatedEvent(ServiceMessageEvent):
    service_type = "supergroup_chat_created"


class ChannelChatCreatedEvent(ServiceMessageEvent):
    service_type = "channel_chat_created"


class MessageAutoDeleteTimerChangedEvent(ServiceMessageEvent):
    service_type = "message_auto_delete_timer_changed"


class MigrateToChatIdEvent(ServiceMessageEvent):
    service_type = "migrate_to_chat_id"


class MigrateFromChatIdEvent(ServiceMessageEvent):
    service_type = "migrate_from_chat_id"


class SuccessfulPaymentEvent(ServiceMessageEvent):
    service_type = "successful_payment"


class RefundedPaymentEvent(ServiceMessageEvent):
    service_type = "refunded_payment"


class UsersSharedEvent(ServiceMessageEvent):
    service_type = "users_shared"


class ChatSharedEvent(ServiceMessageEvent):
    service_type = "chat_shared"


class GiftEvent(ServiceMessageEvent):
    service_type = "gift"


class UniqueGiftEvent(ServiceMessageEvent):
    service_type = "unique_gift"


class GiftUpgradeSentEvent(ServiceMessageEvent):
    service_type = "gift_upgrade_sent"


class ConnectedWebsiteEvent(ServiceMessageEvent):
    service_type = "connected_website"


class WriteAccessAllowedEvent(ServiceMessageEvent):
    service_type = "write_access_allowed"


class PassportDataEvent(ServiceMessageEvent):
    service_type = "passport_data"


class ProximityAlertTriggeredEvent(ServiceMessageEvent):
    service_type = "proximity_alert_triggered"


class ChatBoostAddedEvent(ServiceMessageEvent):
    service_type = "boost_added"


class ChatBackgroundSetEvent(ServiceMessageEvent):
    service_type = "chat_background_set"


class ChecklistTasksDoneEvent(ServiceMessageEvent):
    service_type = "checklist_tasks_done"


class ChecklistTasksAddedEvent(ServiceMessageEvent):
    service_type = "checklist_tasks_added"


class CommunityChatAddedEvent(ServiceMessageEvent):
    service_type = "community_chat_added"


class CommunityChatJoinedEvent(ServiceMessageEvent):
    service_type = "community_chat_joined"


class CommunityChatRemovedEvent(ServiceMessageEvent):
    service_type = "community_chat_removed"


class DirectMessagePriceChangedEvent(ServiceMessageEvent):
    service_type = "direct_message_price_changed"


class GiveawayCreatedEvent(ServiceMessageEvent):
    service_type = "giveaway_created"


class GiveawayCompletedEvent(ServiceMessageEvent):
    service_type = "giveaway_completed"


class ManagedBotCreatedEvent(ServiceMessageEvent):
    service_type = "managed_bot_created"


class PaidMessagePriceChangedEvent(ServiceMessageEvent):
    service_type = "paid_message_price_changed"


class PaidMessagesWaivedEvent(ServiceMessageEvent):
    service_type = "paid_messages_waived"


class PollOptionAddedEvent(ServiceMessageEvent):
    service_type = "poll_option_added"


class PollOptionDeletedEvent(ServiceMessageEvent):
    service_type = "poll_option_deleted"


class SuggestedPostApprovedEvent(ServiceMessageEvent):
    service_type = "suggested_post_approved"


class SuggestedPostApprovalFailedEvent(ServiceMessageEvent):
    service_type = "suggested_post_approval_failed"


class SuggestedPostDeclinedEvent(ServiceMessageEvent):
    service_type = "suggested_post_declined"


class SuggestedPostPaidEvent(ServiceMessageEvent):
    service_type = "suggested_post_paid"


class SuggestedPostRefundedEvent(ServiceMessageEvent):
    service_type = "suggested_post_refunded"


class TonWalletTransferEvent(ServiceMessageEvent):
    service_type = "ton_wallet_transfer"


class VideoChatScheduledEvent(ServiceMessageEvent):
    service_type = "video_chat_scheduled"


class VideoChatStartedEvent(ServiceMessageEvent):
    service_type = "video_chat_started"


class VideoChatEndedEvent(ServiceMessageEvent):
    service_type = "video_chat_ended"


class VideoChatParticipantsInvitedEvent(ServiceMessageEvent):
    service_type = "video_chat_participants_invited"


class WebAppDataEvent(ServiceMessageEvent):
    service_type = "web_app_data"


_SERVICE_EVENTS = {
    event.service_type: event for event in ServiceMessageEvent.__subclasses__()
}


class ChatMemberUpdatedEvent(NoticeEvent, model.ChatMemberUpdated):
    _name = "notice.chat_member.updated"


class MyChatMemberUpdatedEvent(ChatMemberUpdatedEvent):
    _name = "notice.my_chat_member.updated"


class PollEvent(NoticeEvent, model.Poll):
    _name = "notice.poll"

    @override
    def get_session_id(self) -> str:
        return f"poll_{self.id}"


class PollAnswerEvent(NoticeEvent, model.PollAnswer):
    _name = "notice.poll_answer"

    @override
    def get_session_id(self) -> str:
        voter = f"chat{self.voter_chat.id}" if self.voter_chat else self.get_user_id()
        return f"poll_{self.poll_id}_{voter}"


class BusinessConnectionEvent(NoticeEvent, model.BusinessConnection):
    _name = "notice.business_connection"


class BusinessMessagesDeletedEvent(NoticeEvent, model.BusinessMessagesDeleted):
    _name = "notice.deleted_business_messages"


class MessageReactionUpdatedEvent(NoticeEvent, model.MessageReactionUpdated):
    _name = "notice.message_reaction"


class MessageReactionCountUpdatedEvent(NoticeEvent, model.MessageReactionCountUpdated):
    _name = "notice.message_reaction_count"


class PaidMediaPurchasedEvent(NoticeEvent, model.PaidMediaPurchased):
    _name = "notice.purchased_paid_media"


class ChatBoostUpdatedEvent(NoticeEvent, model.ChatBoostUpdated):
    _name = "notice.chat_boost"

    @property
    def user(self) -> model.User | None:
        return self.boost.source.user


class ChatBoostRemovedEvent(NoticeEvent, model.ChatBoostRemoved):
    _name = "notice.removed_chat_boost"

    @property
    def user(self) -> model.User | None:
        return self.source.user


class ManagedBotUpdatedEvent(NoticeEvent, model.ManagedBotUpdated):
    _name = "notice.managed_bot"


class BotSubscriptionUpdatedEvent(NoticeEvent, model.BotSubscriptionUpdated):
    _name = "notice.subscription"


class MessageGenerationStoppedEvent(NoticeEvent, model.MessageGenerationStopped):
    _name = "notice.stopped_message_generation"


class RequestEvent(Event):
    _type = _name = "request"


class ChatJoinRequestEvent(RequestEvent, model.ChatJoinRequest):
    _name = "request.chat_join"


class ShippingQueryEvent(RequestEvent, model.ShippingQuery):
    _name = "request.shipping_query"


class PreCheckoutQueryEvent(RequestEvent, model.PreCheckoutQuery):
    _name = "request.pre_checkout_query"


class InlineEvent(Event):
    _type = _name = "inline"

    @override
    def is_tome(self) -> bool:
        return True


class InlineQueryEvent(InlineEvent, model.InlineQuery):
    _name = "inline.query"

    @override
    def get_message(self) -> Message:
        return Message(self.query)


class ChosenInlineResultEvent(InlineEvent, model.ChosenInlineResult):
    _name = "inline.chosen_result"

    @override
    def get_message(self) -> Message:
        return Message(self.query)


class CallbackQueryEvent(InlineEvent, model.CallbackQuery):
    _name = "inline.callback_query"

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
    def get_message(self) -> Message:
        return Message(self.data or self.game_short_name or "")


class WidgetQueryEvent(InlineEvent, model.WidgetQuery):
    _name = "inline.widget_query"

    @override
    def get_message(self) -> Message:
        return Message(self.data)


class SharedWidgetQueryEvent(InlineEvent, model.SharedWidgetQuery):
    _name = "inline.shared_widget_query"

    @override
    def get_message(self) -> Message:
        return Message(self.data)


_UPDATE_EVENTS: dict[str, type[Event]] = {
    "message": MessageEvent,
    "edited_message": EditedMessageEvent,
    "channel_post": ChannelPostEvent,
    "edited_channel_post": EditedChannelPostEvent,
    "business_connection": BusinessConnectionEvent,
    "business_message": BusinessMessageEvent,
    "edited_business_message": EditedBusinessMessageEvent,
    "deleted_business_messages": BusinessMessagesDeletedEvent,
    "guest_message": GuestMessageEvent,
    "message_reaction": MessageReactionUpdatedEvent,
    "message_reaction_count": MessageReactionCountUpdatedEvent,
    "inline_query": InlineQueryEvent,
    "chosen_inline_result": ChosenInlineResultEvent,
    "callback_query": CallbackQueryEvent,
    "widget_query": WidgetQueryEvent,
    "shared_widget_query": SharedWidgetQueryEvent,
    "shipping_query": ShippingQueryEvent,
    "pre_checkout_query": PreCheckoutQueryEvent,
    "purchased_paid_media": PaidMediaPurchasedEvent,
    "poll": PollEvent,
    "poll_answer": PollAnswerEvent,
    "my_chat_member": MyChatMemberUpdatedEvent,
    "chat_member": ChatMemberUpdatedEvent,
    "chat_join_request": ChatJoinRequestEvent,
    "chat_boost": ChatBoostUpdatedEvent,
    "removed_chat_boost": ChatBoostRemovedEvent,
    "managed_bot": ManagedBotUpdatedEvent,
    "subscription": BotSubscriptionUpdatedEvent,
    "stopped_message_generation": MessageGenerationStoppedEvent,
}
