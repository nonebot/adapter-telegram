from .base import Event as Event
from .base import ChatTarget as ChatTarget
from .base import GuestTarget as GuestTarget
from .inline import InlineEvent as InlineEvent
from .inline import InlineQueryEvent as InlineQueryEvent
from .inline import WidgetQueryEvent as WidgetQueryEvent
from .inline import CallbackQueryEvent as CallbackQueryEvent
from .inline import SharedWidgetQueryEvent as SharedWidgetQueryEvent
from .inline import ChosenInlineResultEvent as ChosenInlineResultEvent
from .notice import GiftEvent as GiftEvent
from .notice import PollEvent as PollEvent
from .notice import NoticeEvent as NoticeEvent
from .notice import ChatSharedEvent as ChatSharedEvent
from .notice import PollAnswerEvent as PollAnswerEvent
from .notice import UniqueGiftEvent as UniqueGiftEvent
from .notice import WebAppDataEvent as WebAppDataEvent
from .notice import UsersSharedEvent as UsersSharedEvent
from .notice import NewChatPhotoEvent as NewChatPhotoEvent
from .notice import NewChatTitleEvent as NewChatTitleEvent
from .notice import PassportDataEvent as PassportDataEvent
from .notice import ChatOwnerLeftEvent as ChatOwnerLeftEvent
from .notice import NewChatMemberEvent as NewChatMemberEvent
from .notice import PinnedMessageEvent as PinnedMessageEvent
from .notice import ChatBoostAddedEvent as ChatBoostAddedEvent
from .notice import LeftChatMemberEvent as LeftChatMemberEvent
from .notice import ServiceMessageEvent as ServiceMessageEvent
from .notice import VideoChatEndedEvent as VideoChatEndedEvent
from .notice import DeleteChatPhotoEvent as DeleteChatPhotoEvent
from .notice import GiftUpgradeSentEvent as GiftUpgradeSentEvent
from .notice import GiveawayCreatedEvent as GiveawayCreatedEvent
from .notice import MigrateToChatIdEvent as MigrateToChatIdEvent
from .notice import PollOptionAddedEvent as PollOptionAddedEvent
from .notice import RefundedPaymentEvent as RefundedPaymentEvent
from .notice import ChatBoostRemovedEvent as ChatBoostRemovedEvent
from .notice import ChatBoostUpdatedEvent as ChatBoostUpdatedEvent
from .notice import ChatOwnerChangedEvent as ChatOwnerChangedEvent
from .notice import ConnectedWebsiteEvent as ConnectedWebsiteEvent
from .notice import ForumTopicClosedEvent as ForumTopicClosedEvent
from .notice import ForumTopicEditedEvent as ForumTopicEditedEvent
from .notice import GroupChatCreatedEvent as GroupChatCreatedEvent
from .notice import VideoChatStartedEvent as VideoChatStartedEvent
from .notice import ChatBackgroundSetEvent as ChatBackgroundSetEvent
from .notice import ChatMemberUpdatedEvent as ChatMemberUpdatedEvent
from .notice import ForumTopicCreatedEvent as ForumTopicCreatedEvent
from .notice import GiveawayCompletedEvent as GiveawayCompletedEvent
from .notice import ManagedBotCreatedEvent as ManagedBotCreatedEvent
from .notice import ManagedBotUpdatedEvent as ManagedBotUpdatedEvent
from .notice import MigrateFromChatIdEvent as MigrateFromChatIdEvent
from .notice import PollOptionDeletedEvent as PollOptionDeletedEvent
from .notice import SuccessfulPaymentEvent as SuccessfulPaymentEvent
from .notice import SuggestedPostPaidEvent as SuggestedPostPaidEvent
from .notice import TonWalletTransferEvent as TonWalletTransferEvent
from .notice import BusinessConnectionEvent as BusinessConnectionEvent
from .notice import ChannelChatCreatedEvent as ChannelChatCreatedEvent
from .notice import ChecklistTasksDoneEvent as ChecklistTasksDoneEvent
from .notice import CommunityChatAddedEvent as CommunityChatAddedEvent
from .notice import ForumTopicReopenedEvent as ForumTopicReopenedEvent
from .notice import PaidMediaPurchasedEvent as PaidMediaPurchasedEvent
from .notice import PaidMessagesWaivedEvent as PaidMessagesWaivedEvent
from .notice import VideoChatScheduledEvent as VideoChatScheduledEvent
from .notice import WriteAccessAllowedEvent as WriteAccessAllowedEvent
from .notice import ChecklistTasksAddedEvent as ChecklistTasksAddedEvent
from .notice import CommunityChatJoinedEvent as CommunityChatJoinedEvent
from .notice import MyChatMemberUpdatedEvent as MyChatMemberUpdatedEvent
from .notice import CommunityChatRemovedEvent as CommunityChatRemovedEvent
from .notice import SuggestedPostApprovedEvent as SuggestedPostApprovedEvent
from .notice import SuggestedPostDeclinedEvent as SuggestedPostDeclinedEvent
from .notice import SuggestedPostRefundedEvent as SuggestedPostRefundedEvent
from .notice import SupergroupChatCreatedEvent as SupergroupChatCreatedEvent
from .notice import BotSubscriptionUpdatedEvent as BotSubscriptionUpdatedEvent
from .notice import MessageReactionUpdatedEvent as MessageReactionUpdatedEvent
from .notice import BusinessMessagesDeletedEvent as BusinessMessagesDeletedEvent
from .notice import GeneralForumTopicHiddenEvent as GeneralForumTopicHiddenEvent
from .notice import PaidMessagePriceChangedEvent as PaidMessagePriceChangedEvent
from .notice import ProximityAlertTriggeredEvent as ProximityAlertTriggeredEvent
from .notice import MessageGenerationStoppedEvent as MessageGenerationStoppedEvent
from .notice import DirectMessagePriceChangedEvent as DirectMessagePriceChangedEvent
from .notice import GeneralForumTopicUnhiddenEvent as GeneralForumTopicUnhiddenEvent
from .notice import MessageReactionCountUpdatedEvent as MessageReactionCountUpdatedEvent
from .notice import SuggestedPostApprovalFailedEvent as SuggestedPostApprovalFailedEvent
from .notice import (
    VideoChatParticipantsInvitedEvent as VideoChatParticipantsInvitedEvent,
)
from .notice import (
    MessageAutoDeleteTimerChangedEvent as MessageAutoDeleteTimerChangedEvent,
)
from .message import MessageEvent as MessageEvent
from .message import ChannelPostEvent as ChannelPostEvent
from .message import GroupMessageEvent as GroupMessageEvent
from .message import GuestMessageEvent as GuestMessageEvent
from .message import EditedMessageEvent as EditedMessageEvent
from .message import PrivateMessageEvent as PrivateMessageEvent
from .message import BusinessMessageEvent as BusinessMessageEvent
from .message import EditedChannelPostEvent as EditedChannelPostEvent
from .message import ForumTopicMessageEvent as ForumTopicMessageEvent
from .message import GroupEditedMessageEvent as GroupEditedMessageEvent
from .message import PrivateEditedMessageEvent as PrivateEditedMessageEvent
from .message import EditedBusinessMessageEvent as EditedBusinessMessageEvent
from .message import ForumTopicEditedMessageEvent as ForumTopicEditedMessageEvent
from .request import RequestEvent as RequestEvent
from .request import ShippingQueryEvent as ShippingQueryEvent
from .request import ChatJoinRequestEvent as ChatJoinRequestEvent
from .request import PreCheckoutQueryEvent as PreCheckoutQueryEvent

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
