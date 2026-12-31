from typing import ClassVar
from typing_extensions import override

from .. import model
from .base import Event, ChatTarget, _FromUserEvent
from .message import _ChatMessageEvent
from ..message import Message


class NoticeEvent(Event):
    _type = _name = "notice"

    @property
    @override
    def _sender(self) -> model.User | None:
        if isinstance(
            self,
            (
                model.PollAnswer,
                model.BusinessConnection,
                model.MessageReactionUpdated,
                model.ManagedBotUpdated,
                model.BotSubscriptionUpdated,
                ChatBoostUpdatedEvent,
                ChatBoostRemovedEvent,
            ),
        ):
            return self.user
        return None


class _ChatNotice(NoticeEvent):
    chat: model.Chat

    @override
    def get_target(self) -> ChatTarget:
        return ChatTarget(self.chat.id)

    @override
    def get_session_id(self) -> str:
        return self.get_target().session_id(self.chat.type, self._sender)


class ServiceMessageEvent(_ChatMessageEvent, NoticeEvent):
    service_type: ClassVar[str]
    _service_events: ClassVar[dict[str, type["ServiceMessageEvent"]]] = {}

    @classmethod
    @override
    def __pydantic_init_subclass__(cls, **kwargs: object) -> None:
        super().__pydantic_init_subclass__(**kwargs)
        if "service_type" in vars(cls):
            cls._service_events[cls.service_type] = cls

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


class ChatMemberUpdatedEvent(_FromUserEvent, _ChatNotice, model.ChatMemberUpdated):
    _update_field = "chat_member"
    _name = "notice.chat_member.updated"


class MyChatMemberUpdatedEvent(ChatMemberUpdatedEvent):
    _update_field = "my_chat_member"
    _name = "notice.my_chat_member.updated"


class PollEvent(NoticeEvent, model.Poll):
    _update_field = "poll"
    _name = "notice.poll"

    @override
    def get_session_id(self) -> str:
        return f"poll_{self.id}"


class PollAnswerEvent(NoticeEvent, model.PollAnswer):
    _update_field = "poll_answer"
    _name = "notice.poll_answer"

    @override
    def get_session_id(self) -> str:
        voter = f"chat{self.voter_chat.id}" if self.voter_chat else self.get_user_id()
        return f"poll_{self.poll_id}_{voter}"


class BusinessConnectionEvent(NoticeEvent, model.BusinessConnection):
    _update_field = "business_connection"
    _name = "notice.business_connection"


class BusinessMessagesDeletedEvent(_ChatNotice, model.BusinessMessagesDeleted):
    _update_field = "deleted_business_messages"
    _name = "notice.deleted_business_messages"

    @override
    def get_target(self) -> ChatTarget:
        return ChatTarget(
            self.chat.id, business_connection_id=self.business_connection_id
        )


class MessageReactionUpdatedEvent(_ChatNotice, model.MessageReactionUpdated):
    _update_field = "message_reaction"
    _name = "notice.message_reaction"

    @override
    def get_session_id(self) -> str:
        return self.get_target().session_id(self.chat.type, self.user, self.actor_chat)


class MessageReactionCountUpdatedEvent(_ChatNotice, model.MessageReactionCountUpdated):
    _update_field = "message_reaction_count"
    _name = "notice.message_reaction_count"


class PaidMediaPurchasedEvent(_FromUserEvent, NoticeEvent, model.PaidMediaPurchased):
    _update_field = "purchased_paid_media"
    _name = "notice.purchased_paid_media"


class ChatBoostUpdatedEvent(_ChatNotice, model.ChatBoostUpdated):
    _update_field = "chat_boost"
    _name = "notice.chat_boost"

    @property
    def user(self) -> model.User | None:
        return self.boost.source.user


class ChatBoostRemovedEvent(_ChatNotice, model.ChatBoostRemoved):
    _update_field = "removed_chat_boost"
    _name = "notice.removed_chat_boost"

    @property
    def user(self) -> model.User | None:
        return self.source.user


class ManagedBotUpdatedEvent(NoticeEvent, model.ManagedBotUpdated):
    _update_field = "managed_bot"
    _name = "notice.managed_bot"


class BotSubscriptionUpdatedEvent(NoticeEvent, model.BotSubscriptionUpdated):
    _update_field = "subscription"
    _name = "notice.subscription"


class MessageGenerationStoppedEvent(_ChatNotice, model.MessageGenerationStopped):
    _update_field = "stopped_message_generation"
    _name = "notice.stopped_message_generation"

    @override
    def get_target(self) -> ChatTarget:
        thread = self.message_thread_id if self.chat.type == "private" else None
        return ChatTarget(self.chat.id, message_thread_id=thread)
