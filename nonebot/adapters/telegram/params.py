# Telegram Bot API 10.5，由 scripts/generate.py 生成。
from typing import Literal, TypedDict, NotRequired

from .model import (
    DiceEmoji,
    InputFile,
    ParseMode,
    StoryArea,
    BotCommand,
    ForceReply,
    InputMedia,
    MenuButton,
    InputSticker,
    LabeledPrice,
    MaskPosition,
    ReactionType,
    MessageEntity,
    ChatActionType,
    InputChecklist,
    InputPaidMedia,
    InputPollMedia,
    KeyboardButton,
    ShippingOption,
    BotCommandScope,
    ChatPermissions,
    InputMediaAudio,
    InputMediaPhoto,
    InputMediaVideo,
    InputPollOption,
    ReplyParameters,
    InputRichMessage,
    AcceptedGiftTypes,
    InlineQueryResult,
    InputProfilePhoto,
    InputStoryContent,
    InputMediaDocument,
    LinkPreviewOptions,
    InputMediaLivePhoto,
    ReplyKeyboardMarkup,
    ReplyKeyboardRemove,
    InlineKeyboardMarkup,
    PassportElementError,
    ChatAdministratorRights,
    SuggestedPostParameters,
    InlineQueryResultsButton,
    EphemeralMessageParameters,
)


class GetUpdatesParams(TypedDict):
    offset: NotRequired[int | None]
    limit: NotRequired[int | None]
    timeout: NotRequired[int | None]
    allowed_updates: NotRequired[list[str] | None]


class SetWebhookParams(TypedDict):
    url: str
    certificate: NotRequired[InputFile | None]
    ip_address: NotRequired[str | None]
    max_connections: NotRequired[int | None]
    allowed_updates: NotRequired[list[str] | None]
    drop_pending_updates: NotRequired[bool | None]
    secret_token: NotRequired[str | None]


class DeleteWebhookParams(TypedDict):
    drop_pending_updates: NotRequired[bool | None]


class SendMessageParams(TypedDict):
    business_connection_id: NotRequired[str | None]
    chat_id: NotRequired[int | str | None]
    message_thread_id: NotRequired[int | None]
    direct_messages_topic_id: NotRequired[int | None]
    ephemeral_message_parameters: NotRequired[EphemeralMessageParameters | None]
    text: str
    parse_mode: NotRequired[ParseMode | None]
    entities: NotRequired[list[MessageEntity] | None]
    link_preview_options: NotRequired[LinkPreviewOptions | None]
    disable_notification: NotRequired[bool | None]
    protect_content: NotRequired[bool | None]
    allow_paid_broadcast: NotRequired[bool | None]
    message_effect_id: NotRequired[str | None]
    suggested_post_parameters: NotRequired[SuggestedPostParameters | None]
    reply_parameters: NotRequired[ReplyParameters | None]
    reply_markup: NotRequired[
        InlineKeyboardMarkup
        | ReplyKeyboardMarkup
        | ReplyKeyboardRemove
        | ForceReply
        | None
    ]


class ForwardMessageParams(TypedDict):
    chat_id: int | str
    message_thread_id: NotRequired[int | None]
    direct_messages_topic_id: NotRequired[int | None]
    from_chat_id: int | str
    video_start_timestamp: NotRequired[int | None]
    disable_notification: NotRequired[bool | None]
    protect_content: NotRequired[bool | None]
    message_effect_id: NotRequired[str | None]
    suggested_post_parameters: NotRequired[SuggestedPostParameters | None]
    message_id: int


class ForwardMessagesParams(TypedDict):
    chat_id: int | str
    message_thread_id: NotRequired[int | None]
    direct_messages_topic_id: NotRequired[int | None]
    from_chat_id: int | str
    message_ids: list[int]
    disable_notification: NotRequired[bool | None]
    protect_content: NotRequired[bool | None]


class CopyMessageParams(TypedDict):
    chat_id: int | str
    message_thread_id: NotRequired[int | None]
    direct_messages_topic_id: NotRequired[int | None]
    from_chat_id: int | str
    message_id: int
    video_start_timestamp: NotRequired[int | None]
    caption: NotRequired[str | None]
    parse_mode: NotRequired[ParseMode | None]
    caption_entities: NotRequired[list[MessageEntity] | None]
    show_caption_above_media: NotRequired[bool | None]
    disable_notification: NotRequired[bool | None]
    protect_content: NotRequired[bool | None]
    allow_paid_broadcast: NotRequired[bool | None]
    message_effect_id: NotRequired[str | None]
    suggested_post_parameters: NotRequired[SuggestedPostParameters | None]
    reply_parameters: NotRequired[ReplyParameters | None]
    reply_markup: NotRequired[
        InlineKeyboardMarkup
        | ReplyKeyboardMarkup
        | ReplyKeyboardRemove
        | ForceReply
        | None
    ]


class CopyMessagesParams(TypedDict):
    chat_id: int | str
    message_thread_id: NotRequired[int | None]
    direct_messages_topic_id: NotRequired[int | None]
    from_chat_id: int | str
    message_ids: list[int]
    disable_notification: NotRequired[bool | None]
    protect_content: NotRequired[bool | None]
    remove_caption: NotRequired[bool | None]


class SendPhotoParams(TypedDict):
    business_connection_id: NotRequired[str | None]
    chat_id: NotRequired[int | str | None]
    message_thread_id: NotRequired[int | None]
    direct_messages_topic_id: NotRequired[int | None]
    ephemeral_message_parameters: NotRequired[EphemeralMessageParameters | None]
    photo: InputFile | str
    caption: NotRequired[str | None]
    parse_mode: NotRequired[ParseMode | None]
    caption_entities: NotRequired[list[MessageEntity] | None]
    show_caption_above_media: NotRequired[bool | None]
    has_spoiler: NotRequired[bool | None]
    disable_notification: NotRequired[bool | None]
    protect_content: NotRequired[bool | None]
    allow_paid_broadcast: NotRequired[bool | None]
    message_effect_id: NotRequired[str | None]
    suggested_post_parameters: NotRequired[SuggestedPostParameters | None]
    reply_parameters: NotRequired[ReplyParameters | None]
    reply_markup: NotRequired[
        InlineKeyboardMarkup
        | ReplyKeyboardMarkup
        | ReplyKeyboardRemove
        | ForceReply
        | None
    ]


class SendLivePhotoParams(TypedDict):
    business_connection_id: NotRequired[str | None]
    chat_id: NotRequired[int | str | None]
    message_thread_id: NotRequired[int | None]
    direct_messages_topic_id: NotRequired[int | None]
    ephemeral_message_parameters: NotRequired[EphemeralMessageParameters | None]
    live_photo: InputFile | str
    photo: InputFile | str
    caption: NotRequired[str | None]
    parse_mode: NotRequired[ParseMode | None]
    caption_entities: NotRequired[list[MessageEntity] | None]
    show_caption_above_media: NotRequired[bool | None]
    has_spoiler: NotRequired[bool | None]
    disable_notification: NotRequired[bool | None]
    protect_content: NotRequired[bool | None]
    allow_paid_broadcast: NotRequired[bool | None]
    message_effect_id: NotRequired[str | None]
    suggested_post_parameters: NotRequired[SuggestedPostParameters | None]
    reply_parameters: NotRequired[ReplyParameters | None]
    reply_markup: NotRequired[
        InlineKeyboardMarkup
        | ReplyKeyboardMarkup
        | ReplyKeyboardRemove
        | ForceReply
        | None
    ]


class SendAudioParams(TypedDict):
    business_connection_id: NotRequired[str | None]
    chat_id: NotRequired[int | str | None]
    message_thread_id: NotRequired[int | None]
    direct_messages_topic_id: NotRequired[int | None]
    ephemeral_message_parameters: NotRequired[EphemeralMessageParameters | None]
    audio: InputFile | str
    caption: NotRequired[str | None]
    parse_mode: NotRequired[ParseMode | None]
    caption_entities: NotRequired[list[MessageEntity] | None]
    duration: NotRequired[int | None]
    performer: NotRequired[str | None]
    title: NotRequired[str | None]
    thumbnail: NotRequired[InputFile | str | None]
    disable_notification: NotRequired[bool | None]
    protect_content: NotRequired[bool | None]
    allow_paid_broadcast: NotRequired[bool | None]
    message_effect_id: NotRequired[str | None]
    suggested_post_parameters: NotRequired[SuggestedPostParameters | None]
    reply_parameters: NotRequired[ReplyParameters | None]
    reply_markup: NotRequired[
        InlineKeyboardMarkup
        | ReplyKeyboardMarkup
        | ReplyKeyboardRemove
        | ForceReply
        | None
    ]


class SendDocumentParams(TypedDict):
    business_connection_id: NotRequired[str | None]
    chat_id: NotRequired[int | str | None]
    message_thread_id: NotRequired[int | None]
    direct_messages_topic_id: NotRequired[int | None]
    ephemeral_message_parameters: NotRequired[EphemeralMessageParameters | None]
    document: InputFile | str
    thumbnail: NotRequired[InputFile | str | None]
    caption: NotRequired[str | None]
    parse_mode: NotRequired[ParseMode | None]
    caption_entities: NotRequired[list[MessageEntity] | None]
    disable_content_type_detection: NotRequired[bool | None]
    disable_notification: NotRequired[bool | None]
    protect_content: NotRequired[bool | None]
    allow_paid_broadcast: NotRequired[bool | None]
    message_effect_id: NotRequired[str | None]
    suggested_post_parameters: NotRequired[SuggestedPostParameters | None]
    reply_parameters: NotRequired[ReplyParameters | None]
    reply_markup: NotRequired[
        InlineKeyboardMarkup
        | ReplyKeyboardMarkup
        | ReplyKeyboardRemove
        | ForceReply
        | None
    ]


class SendVideoParams(TypedDict):
    business_connection_id: NotRequired[str | None]
    chat_id: NotRequired[int | str | None]
    message_thread_id: NotRequired[int | None]
    direct_messages_topic_id: NotRequired[int | None]
    ephemeral_message_parameters: NotRequired[EphemeralMessageParameters | None]
    video: InputFile | str
    duration: NotRequired[int | None]
    width: NotRequired[int | None]
    height: NotRequired[int | None]
    thumbnail: NotRequired[InputFile | str | None]
    cover: NotRequired[InputFile | str | None]
    start_timestamp: NotRequired[int | None]
    caption: NotRequired[str | None]
    parse_mode: NotRequired[ParseMode | None]
    caption_entities: NotRequired[list[MessageEntity] | None]
    show_caption_above_media: NotRequired[bool | None]
    has_spoiler: NotRequired[bool | None]
    supports_streaming: NotRequired[bool | None]
    disable_notification: NotRequired[bool | None]
    protect_content: NotRequired[bool | None]
    allow_paid_broadcast: NotRequired[bool | None]
    message_effect_id: NotRequired[str | None]
    suggested_post_parameters: NotRequired[SuggestedPostParameters | None]
    reply_parameters: NotRequired[ReplyParameters | None]
    reply_markup: NotRequired[
        InlineKeyboardMarkup
        | ReplyKeyboardMarkup
        | ReplyKeyboardRemove
        | ForceReply
        | None
    ]


class SendAnimationParams(TypedDict):
    business_connection_id: NotRequired[str | None]
    chat_id: NotRequired[int | str | None]
    message_thread_id: NotRequired[int | None]
    direct_messages_topic_id: NotRequired[int | None]
    ephemeral_message_parameters: NotRequired[EphemeralMessageParameters | None]
    animation: InputFile | str
    duration: NotRequired[int | None]
    width: NotRequired[int | None]
    height: NotRequired[int | None]
    thumbnail: NotRequired[InputFile | str | None]
    caption: NotRequired[str | None]
    parse_mode: NotRequired[ParseMode | None]
    caption_entities: NotRequired[list[MessageEntity] | None]
    show_caption_above_media: NotRequired[bool | None]
    has_spoiler: NotRequired[bool | None]
    disable_notification: NotRequired[bool | None]
    protect_content: NotRequired[bool | None]
    allow_paid_broadcast: NotRequired[bool | None]
    message_effect_id: NotRequired[str | None]
    suggested_post_parameters: NotRequired[SuggestedPostParameters | None]
    reply_parameters: NotRequired[ReplyParameters | None]
    reply_markup: NotRequired[
        InlineKeyboardMarkup
        | ReplyKeyboardMarkup
        | ReplyKeyboardRemove
        | ForceReply
        | None
    ]


class SendVoiceParams(TypedDict):
    business_connection_id: NotRequired[str | None]
    chat_id: NotRequired[int | str | None]
    message_thread_id: NotRequired[int | None]
    direct_messages_topic_id: NotRequired[int | None]
    ephemeral_message_parameters: NotRequired[EphemeralMessageParameters | None]
    voice: InputFile | str
    caption: NotRequired[str | None]
    parse_mode: NotRequired[ParseMode | None]
    caption_entities: NotRequired[list[MessageEntity] | None]
    duration: NotRequired[int | None]
    disable_notification: NotRequired[bool | None]
    protect_content: NotRequired[bool | None]
    allow_paid_broadcast: NotRequired[bool | None]
    message_effect_id: NotRequired[str | None]
    suggested_post_parameters: NotRequired[SuggestedPostParameters | None]
    reply_parameters: NotRequired[ReplyParameters | None]
    reply_markup: NotRequired[
        InlineKeyboardMarkup
        | ReplyKeyboardMarkup
        | ReplyKeyboardRemove
        | ForceReply
        | None
    ]


class SendVideoNoteParams(TypedDict):
    business_connection_id: NotRequired[str | None]
    chat_id: NotRequired[int | str | None]
    message_thread_id: NotRequired[int | None]
    direct_messages_topic_id: NotRequired[int | None]
    ephemeral_message_parameters: NotRequired[EphemeralMessageParameters | None]
    video_note: InputFile | str
    duration: NotRequired[int | None]
    length: NotRequired[int | None]
    thumbnail: NotRequired[InputFile | str | None]
    disable_notification: NotRequired[bool | None]
    protect_content: NotRequired[bool | None]
    allow_paid_broadcast: NotRequired[bool | None]
    message_effect_id: NotRequired[str | None]
    suggested_post_parameters: NotRequired[SuggestedPostParameters | None]
    reply_parameters: NotRequired[ReplyParameters | None]
    reply_markup: NotRequired[
        InlineKeyboardMarkup
        | ReplyKeyboardMarkup
        | ReplyKeyboardRemove
        | ForceReply
        | None
    ]


class SendWidgetParams(TypedDict):
    chat_id: int | str
    message_thread_id: NotRequired[int | None]
    html: str
    width: NotRequired[int | None]
    height: NotRequired[int | None]
    public_data: NotRequired[str | None]
    chat_data: NotRequired[str | None]
    caption: NotRequired[str | None]
    parse_mode: NotRequired[ParseMode | None]
    caption_entities: NotRequired[list[MessageEntity] | None]
    show_caption_above_media: NotRequired[bool | None]
    allow_queries: NotRequired[bool | None]
    is_shared: NotRequired[bool | None]
    disable_notification: NotRequired[bool | None]
    protect_content: NotRequired[bool | None]
    allow_paid_broadcast: NotRequired[bool | None]
    message_effect_id: NotRequired[str | None]
    reply_parameters: NotRequired[ReplyParameters | None]
    reply_markup: NotRequired[
        InlineKeyboardMarkup
        | ReplyKeyboardMarkup
        | ReplyKeyboardRemove
        | ForceReply
        | None
    ]


class SendSharedWidgetParams(TypedDict):
    chat_id: int | str
    message_thread_id: NotRequired[int | None]
    widget_id: str
    chat_data: NotRequired[str | None]
    caption: NotRequired[str | None]
    parse_mode: NotRequired[ParseMode | None]
    caption_entities: NotRequired[list[MessageEntity] | None]
    show_caption_above_media: NotRequired[bool | None]
    disable_notification: NotRequired[bool | None]
    protect_content: NotRequired[bool | None]
    allow_paid_broadcast: NotRequired[bool | None]
    message_effect_id: NotRequired[str | None]
    reply_parameters: NotRequired[ReplyParameters | None]
    reply_markup: NotRequired[
        InlineKeyboardMarkup
        | ReplyKeyboardMarkup
        | ReplyKeyboardRemove
        | ForceReply
        | None
    ]


class SendPaidMediaParams(TypedDict):
    business_connection_id: NotRequired[str | None]
    chat_id: int | str
    message_thread_id: NotRequired[int | None]
    direct_messages_topic_id: NotRequired[int | None]
    star_count: int
    media: list[InputPaidMedia]
    payload: NotRequired[str | None]
    caption: NotRequired[str | None]
    parse_mode: NotRequired[ParseMode | None]
    caption_entities: NotRequired[list[MessageEntity] | None]
    show_caption_above_media: NotRequired[bool | None]
    disable_notification: NotRequired[bool | None]
    protect_content: NotRequired[bool | None]
    allow_paid_broadcast: NotRequired[bool | None]
    suggested_post_parameters: NotRequired[SuggestedPostParameters | None]
    reply_parameters: NotRequired[ReplyParameters | None]
    reply_markup: NotRequired[
        InlineKeyboardMarkup
        | ReplyKeyboardMarkup
        | ReplyKeyboardRemove
        | ForceReply
        | None
    ]


class SendMediaGroupParams(TypedDict):
    business_connection_id: NotRequired[str | None]
    chat_id: int | str
    message_thread_id: NotRequired[int | None]
    direct_messages_topic_id: NotRequired[int | None]
    media: list[
        InputMediaAudio
        | InputMediaDocument
        | InputMediaLivePhoto
        | InputMediaPhoto
        | InputMediaVideo
    ]
    disable_notification: NotRequired[bool | None]
    protect_content: NotRequired[bool | None]
    allow_paid_broadcast: NotRequired[bool | None]
    message_effect_id: NotRequired[str | None]
    reply_parameters: NotRequired[ReplyParameters | None]


class SendLocationParams(TypedDict):
    business_connection_id: NotRequired[str | None]
    chat_id: NotRequired[int | str | None]
    message_thread_id: NotRequired[int | None]
    direct_messages_topic_id: NotRequired[int | None]
    ephemeral_message_parameters: NotRequired[EphemeralMessageParameters | None]
    latitude: float
    longitude: float
    horizontal_accuracy: NotRequired[float | None]
    live_period: NotRequired[int | None]
    heading: NotRequired[int | None]
    proximity_alert_radius: NotRequired[int | None]
    disable_notification: NotRequired[bool | None]
    protect_content: NotRequired[bool | None]
    allow_paid_broadcast: NotRequired[bool | None]
    message_effect_id: NotRequired[str | None]
    suggested_post_parameters: NotRequired[SuggestedPostParameters | None]
    reply_parameters: NotRequired[ReplyParameters | None]
    reply_markup: NotRequired[
        InlineKeyboardMarkup
        | ReplyKeyboardMarkup
        | ReplyKeyboardRemove
        | ForceReply
        | None
    ]


class SendVenueParams(TypedDict):
    business_connection_id: NotRequired[str | None]
    chat_id: NotRequired[int | str | None]
    message_thread_id: NotRequired[int | None]
    direct_messages_topic_id: NotRequired[int | None]
    ephemeral_message_parameters: NotRequired[EphemeralMessageParameters | None]
    latitude: float
    longitude: float
    title: str
    address: str
    foursquare_id: NotRequired[str | None]
    foursquare_type: NotRequired[str | None]
    google_place_id: NotRequired[str | None]
    google_place_type: NotRequired[str | None]
    disable_notification: NotRequired[bool | None]
    protect_content: NotRequired[bool | None]
    allow_paid_broadcast: NotRequired[bool | None]
    message_effect_id: NotRequired[str | None]
    suggested_post_parameters: NotRequired[SuggestedPostParameters | None]
    reply_parameters: NotRequired[ReplyParameters | None]
    reply_markup: NotRequired[
        InlineKeyboardMarkup
        | ReplyKeyboardMarkup
        | ReplyKeyboardRemove
        | ForceReply
        | None
    ]


class SendContactParams(TypedDict):
    business_connection_id: NotRequired[str | None]
    chat_id: NotRequired[int | str | None]
    message_thread_id: NotRequired[int | None]
    direct_messages_topic_id: NotRequired[int | None]
    ephemeral_message_parameters: NotRequired[EphemeralMessageParameters | None]
    phone_number: str
    first_name: str
    last_name: NotRequired[str | None]
    vcard: NotRequired[str | None]
    disable_notification: NotRequired[bool | None]
    protect_content: NotRequired[bool | None]
    allow_paid_broadcast: NotRequired[bool | None]
    message_effect_id: NotRequired[str | None]
    suggested_post_parameters: NotRequired[SuggestedPostParameters | None]
    reply_parameters: NotRequired[ReplyParameters | None]
    reply_markup: NotRequired[
        InlineKeyboardMarkup
        | ReplyKeyboardMarkup
        | ReplyKeyboardRemove
        | ForceReply
        | None
    ]


class SendPollParams(TypedDict):
    business_connection_id: NotRequired[str | None]
    chat_id: int | str
    message_thread_id: NotRequired[int | None]
    question: str
    question_parse_mode: NotRequired[ParseMode | None]
    question_entities: NotRequired[list[MessageEntity] | None]
    options: list[InputPollOption]
    is_anonymous: NotRequired[bool | None]
    type: NotRequired[Literal["quiz", "regular"] | None]
    allows_multiple_answers: NotRequired[bool | None]
    allows_revoting: NotRequired[bool | None]
    shuffle_options: NotRequired[bool | None]
    allow_adding_options: NotRequired[bool | None]
    hide_results_until_closes: NotRequired[bool | None]
    members_only: NotRequired[bool | None]
    country_codes: NotRequired[list[str] | None]
    correct_option_ids: NotRequired[list[int] | None]
    explanation: NotRequired[str | None]
    explanation_parse_mode: NotRequired[ParseMode | None]
    explanation_entities: NotRequired[list[MessageEntity] | None]
    explanation_media: NotRequired[InputPollMedia | None]
    open_period: NotRequired[int | None]
    close_date: NotRequired[int | None]
    is_closed: NotRequired[bool | None]
    description: NotRequired[str | None]
    description_parse_mode: NotRequired[ParseMode | None]
    description_entities: NotRequired[list[MessageEntity] | None]
    media: NotRequired[InputPollMedia | None]
    disable_notification: NotRequired[bool | None]
    protect_content: NotRequired[bool | None]
    allow_paid_broadcast: NotRequired[bool | None]
    message_effect_id: NotRequired[str | None]
    reply_parameters: NotRequired[ReplyParameters | None]
    reply_markup: NotRequired[
        InlineKeyboardMarkup
        | ReplyKeyboardMarkup
        | ReplyKeyboardRemove
        | ForceReply
        | None
    ]


class SendChecklistParams(TypedDict):
    business_connection_id: str
    chat_id: int | str
    checklist: InputChecklist
    disable_notification: NotRequired[bool | None]
    protect_content: NotRequired[bool | None]
    message_effect_id: NotRequired[str | None]
    reply_parameters: NotRequired[ReplyParameters | None]
    reply_markup: NotRequired[InlineKeyboardMarkup | None]


class SendDiceParams(TypedDict):
    business_connection_id: NotRequired[str | None]
    chat_id: int | str
    message_thread_id: NotRequired[int | None]
    direct_messages_topic_id: NotRequired[int | None]
    emoji: NotRequired[DiceEmoji | None]
    disable_notification: NotRequired[bool | None]
    protect_content: NotRequired[bool | None]
    allow_paid_broadcast: NotRequired[bool | None]
    message_effect_id: NotRequired[str | None]
    suggested_post_parameters: NotRequired[SuggestedPostParameters | None]
    reply_parameters: NotRequired[ReplyParameters | None]
    reply_markup: NotRequired[
        InlineKeyboardMarkup
        | ReplyKeyboardMarkup
        | ReplyKeyboardRemove
        | ForceReply
        | None
    ]


class SendMessageDraftParams(TypedDict):
    chat_id: int
    message_thread_id: NotRequired[int | None]
    draft_id: int
    text: NotRequired[str | None]
    parse_mode: NotRequired[ParseMode | None]
    entities: NotRequired[list[MessageEntity] | None]
    can_stop: NotRequired[bool | None]
    keep_on_stop: NotRequired[bool | None]


class SendChatActionParams(TypedDict):
    business_connection_id: NotRequired[str | None]
    chat_id: int | str
    message_thread_id: NotRequired[int | None]
    action: ChatActionType


class SetMessageReactionParams(TypedDict):
    chat_id: int | str
    message_id: int
    reaction: NotRequired[list[ReactionType] | None]
    is_big: NotRequired[bool | None]


class GetUserProfilePhotosParams(TypedDict):
    user_id: int
    offset: NotRequired[int | None]
    limit: NotRequired[int | None]


class GetUserProfileAudiosParams(TypedDict):
    user_id: int
    offset: NotRequired[int | None]
    limit: NotRequired[int | None]


class SetUserEmojiStatusParams(TypedDict):
    user_id: int
    emoji_status_custom_emoji_id: NotRequired[str | None]
    emoji_status_expiration_date: NotRequired[int | None]


class GetFileParams(TypedDict):
    file_id: str


class BanChatMemberParams(TypedDict):
    chat_id: int | str
    user_id: int
    until_date: NotRequired[int | None]
    revoke_messages: NotRequired[bool | None]


class UnbanChatMemberParams(TypedDict):
    chat_id: int | str
    user_id: int
    only_if_banned: NotRequired[bool | None]


class RestrictChatMemberParams(TypedDict):
    chat_id: int | str
    user_id: int
    permissions: ChatPermissions
    use_independent_chat_permissions: NotRequired[bool | None]
    until_date: NotRequired[int | None]


class PromoteChatMemberParams(TypedDict):
    chat_id: int | str
    user_id: int
    is_anonymous: NotRequired[bool | None]
    can_manage_chat: NotRequired[bool | None]
    can_delete_messages: NotRequired[bool | None]
    can_manage_video_chats: NotRequired[bool | None]
    can_restrict_members: NotRequired[bool | None]
    can_promote_members: NotRequired[bool | None]
    can_change_info: NotRequired[bool | None]
    can_invite_users: NotRequired[bool | None]
    can_post_stories: NotRequired[bool | None]
    can_edit_stories: NotRequired[bool | None]
    can_delete_stories: NotRequired[bool | None]
    can_post_messages: NotRequired[bool | None]
    can_edit_messages: NotRequired[bool | None]
    can_pin_messages: NotRequired[bool | None]
    can_manage_topics: NotRequired[bool | None]
    can_manage_direct_messages: NotRequired[bool | None]
    can_manage_tags: NotRequired[bool | None]
    can_send_welcome_messages: NotRequired[bool | None]


class SetChatAdministratorCustomTitleParams(TypedDict):
    chat_id: int | str
    user_id: int
    custom_title: str


class SetChatMemberTagParams(TypedDict):
    chat_id: int | str
    user_id: int
    tag: NotRequired[str | None]


class BanChatSenderChatParams(TypedDict):
    chat_id: int | str
    sender_chat_id: int


class UnbanChatSenderChatParams(TypedDict):
    chat_id: int | str
    sender_chat_id: int


class SetChatPermissionsParams(TypedDict):
    chat_id: int | str
    permissions: ChatPermissions
    use_independent_chat_permissions: NotRequired[bool | None]


class ExportChatInviteLinkParams(TypedDict):
    chat_id: int | str


class CreateChatInviteLinkParams(TypedDict):
    chat_id: int | str
    name: NotRequired[str | None]
    expire_date: NotRequired[int | None]
    member_limit: NotRequired[int | None]
    creates_join_request: NotRequired[bool | None]


class EditChatInviteLinkParams(TypedDict):
    chat_id: int | str
    invite_link: str
    name: NotRequired[str | None]
    expire_date: NotRequired[int | None]
    member_limit: NotRequired[int | None]
    creates_join_request: NotRequired[bool | None]


class CreateChatSubscriptionInviteLinkParams(TypedDict):
    chat_id: int | str
    name: NotRequired[str | None]
    subscription_period: int
    subscription_price: int


class EditChatSubscriptionInviteLinkParams(TypedDict):
    chat_id: int | str
    invite_link: str
    name: NotRequired[str | None]


class RevokeChatInviteLinkParams(TypedDict):
    chat_id: int | str
    invite_link: str


class ApproveChatJoinRequestParams(TypedDict):
    chat_id: int | str
    user_id: int


class DeclineChatJoinRequestParams(TypedDict):
    chat_id: int | str
    user_id: int


class AnswerChatJoinRequestQueryParams(TypedDict):
    chat_join_request_query_id: str
    result: Literal["approve", "decline", "queue"]


class SendChatJoinRequestWebAppParams(TypedDict):
    chat_join_request_query_id: str
    web_app_url: str


class SetChatPhotoParams(TypedDict):
    chat_id: int | str
    photo: InputFile


class DeleteChatPhotoParams(TypedDict):
    chat_id: int | str


class SetChatTitleParams(TypedDict):
    chat_id: int | str
    title: str


class SetChatDescriptionParams(TypedDict):
    chat_id: int | str
    description: NotRequired[str | None]


class PinChatMessageParams(TypedDict):
    business_connection_id: NotRequired[str | None]
    chat_id: int | str
    message_id: int
    disable_notification: NotRequired[bool | None]


class UnpinChatMessageParams(TypedDict):
    business_connection_id: NotRequired[str | None]
    chat_id: int | str
    message_id: NotRequired[int | None]


class UnpinAllChatMessagesParams(TypedDict):
    chat_id: int | str


class LeaveChatParams(TypedDict):
    chat_id: int | str


class GetChatParams(TypedDict):
    chat_id: int | str


class GetChatAdministratorsParams(TypedDict):
    chat_id: int | str
    return_bots: NotRequired[bool | None]


class GetChatMemberCountParams(TypedDict):
    chat_id: int | str


class GetChatMemberParams(TypedDict):
    chat_id: int | str
    user_id: int


class GetUserPersonalChatMessagesParams(TypedDict):
    user_id: int
    limit: int


class SetChatStickerSetParams(TypedDict):
    chat_id: int | str
    sticker_set_name: str


class DeleteChatStickerSetParams(TypedDict):
    chat_id: int | str


class CreateForumTopicParams(TypedDict):
    chat_id: int | str
    name: str
    icon_color: NotRequired[int | None]
    icon_custom_emoji_id: NotRequired[str | None]


class EditForumTopicParams(TypedDict):
    chat_id: int | str
    message_thread_id: int
    name: NotRequired[str | None]
    icon_custom_emoji_id: NotRequired[str | None]


class CloseForumTopicParams(TypedDict):
    chat_id: int | str
    message_thread_id: int


class ReopenForumTopicParams(TypedDict):
    chat_id: int | str
    message_thread_id: int


class DeleteForumTopicParams(TypedDict):
    chat_id: int | str
    message_thread_id: int


class UnpinAllForumTopicMessagesParams(TypedDict):
    chat_id: int | str
    message_thread_id: int


class EditGeneralForumTopicParams(TypedDict):
    chat_id: int | str
    name: str


class CloseGeneralForumTopicParams(TypedDict):
    chat_id: int | str


class ReopenGeneralForumTopicParams(TypedDict):
    chat_id: int | str


class HideGeneralForumTopicParams(TypedDict):
    chat_id: int | str


class UnhideGeneralForumTopicParams(TypedDict):
    chat_id: int | str


class UnpinAllGeneralForumTopicMessagesParams(TypedDict):
    chat_id: int | str


class AnswerCallbackQueryParams(TypedDict):
    callback_query_id: str
    text: NotRequired[str | None]
    show_alert: NotRequired[bool | None]
    url: NotRequired[str | None]
    cache_time: NotRequired[int | None]


class AnswerWidgetQueryParams(TypedDict):
    widget_query_id: str
    data: NotRequired[str | None]


class AnswerGuestQueryParams(TypedDict):
    guest_query_id: str
    result: InlineQueryResult


class GetUserChatBoostsParams(TypedDict):
    chat_id: int | str
    user_id: int


class GetBusinessConnectionParams(TypedDict):
    business_connection_id: str


class GetManagedBotTokenParams(TypedDict):
    user_id: int


class ReplaceManagedBotTokenParams(TypedDict):
    user_id: int


class GetManagedBotAccessSettingsParams(TypedDict):
    user_id: int


class SetManagedBotAccessSettingsParams(TypedDict):
    user_id: int
    is_access_restricted: bool
    added_user_ids: NotRequired[list[int] | None]


class SetMySettingsParams(TypedDict):
    supports_inline_queries: NotRequired[bool | None]
    inline_query_placeholder: NotRequired[str | None]
    needs_inline_query_location: NotRequired[bool | None]
    inline_feedback_share_denominator: NotRequired[int | None]
    can_join_groups: NotRequired[bool | None]
    can_read_all_group_messages: NotRequired[bool | None]
    can_connect_to_business: NotRequired[bool | None]
    can_manage_bots: NotRequired[bool | None]
    supports_guest_queries: NotRequired[bool | None]
    supports_join_request_queries: NotRequired[bool | None]
    has_topics_enabled: NotRequired[bool | None]
    allows_users_to_create_topics: NotRequired[bool | None]
    has_topic_sidebar: NotRequired[bool | None]
    can_communicate_with_bots: NotRequired[bool | None]
    callback_query_mode: NotRequired[Literal["default", "auto", "inline"] | None]


class SetMyCommandsParams(TypedDict):
    commands: list[BotCommand]
    scope: NotRequired[BotCommandScope | None]
    language_code: NotRequired[str | None]


class DeleteMyCommandsParams(TypedDict):
    scope: NotRequired[BotCommandScope | None]
    language_code: NotRequired[str | None]


class GetMyCommandsParams(TypedDict):
    scope: NotRequired[BotCommandScope | None]
    language_code: NotRequired[str | None]


class SetMyNameParams(TypedDict):
    name: NotRequired[str | None]
    language_code: NotRequired[str | None]


class GetMyNameParams(TypedDict):
    language_code: NotRequired[str | None]


class SetMyDescriptionParams(TypedDict):
    description: NotRequired[str | None]
    language_code: NotRequired[str | None]


class GetMyDescriptionParams(TypedDict):
    language_code: NotRequired[str | None]


class SetMyShortDescriptionParams(TypedDict):
    short_description: NotRequired[str | None]
    language_code: NotRequired[str | None]


class GetMyShortDescriptionParams(TypedDict):
    language_code: NotRequired[str | None]


class SetMyProfilePhotoParams(TypedDict):
    photo: InputProfilePhoto


class SetChatMenuButtonParams(TypedDict):
    chat_id: NotRequired[int | None]
    menu_button: NotRequired[MenuButton | None]


class GetChatMenuButtonParams(TypedDict):
    chat_id: NotRequired[int | None]


class SetMyDefaultAdministratorRightsParams(TypedDict):
    rights: NotRequired[ChatAdministratorRights | None]
    for_channels: NotRequired[bool | None]


class GetMyDefaultAdministratorRightsParams(TypedDict):
    for_channels: NotRequired[bool | None]


class SendGiftParams(TypedDict):
    user_id: NotRequired[int | None]
    chat_id: NotRequired[int | str | None]
    gift_id: str
    pay_for_upgrade: NotRequired[bool | None]
    text: NotRequired[str | None]
    text_parse_mode: NotRequired[ParseMode | None]
    text_entities: NotRequired[list[MessageEntity] | None]


class GiftPremiumSubscriptionParams(TypedDict):
    user_id: int
    month_count: int
    star_count: int
    text: NotRequired[str | None]
    text_parse_mode: NotRequired[ParseMode | None]
    text_entities: NotRequired[list[MessageEntity] | None]


class VerifyUserParams(TypedDict):
    user_id: int
    custom_description: NotRequired[str | None]
    custom_description_parse_mode: NotRequired[ParseMode | None]
    custom_description_entities: NotRequired[list[MessageEntity] | None]


class VerifyChatParams(TypedDict):
    chat_id: int | str
    custom_description: NotRequired[str | None]
    custom_description_parse_mode: NotRequired[ParseMode | None]
    custom_description_entities: NotRequired[list[MessageEntity] | None]


class RemoveUserVerificationParams(TypedDict):
    user_id: int


class RemoveChatVerificationParams(TypedDict):
    chat_id: int | str


class ReadBusinessMessageParams(TypedDict):
    business_connection_id: str
    chat_id: int
    message_id: int


class DeleteBusinessMessagesParams(TypedDict):
    business_connection_id: str
    message_ids: list[int]


class SetBusinessAccountNameParams(TypedDict):
    business_connection_id: str
    first_name: str
    last_name: NotRequired[str | None]


class SetBusinessAccountUsernameParams(TypedDict):
    business_connection_id: str
    username: NotRequired[str | None]


class SetBusinessAccountBioParams(TypedDict):
    business_connection_id: str
    bio: NotRequired[str | None]


class SetBusinessAccountProfilePhotoParams(TypedDict):
    business_connection_id: str
    photo: InputProfilePhoto
    is_public: NotRequired[bool | None]


class RemoveBusinessAccountProfilePhotoParams(TypedDict):
    business_connection_id: str
    is_public: NotRequired[bool | None]


class SetBusinessAccountGiftSettingsParams(TypedDict):
    business_connection_id: str
    show_gift_button: bool
    accepted_gift_types: AcceptedGiftTypes


class GetBusinessAccountStarBalanceParams(TypedDict):
    business_connection_id: str


class TransferBusinessAccountStarsParams(TypedDict):
    business_connection_id: str
    star_count: int


class GetBusinessAccountGiftsParams(TypedDict):
    business_connection_id: str
    exclude_unsaved: NotRequired[bool | None]
    exclude_saved: NotRequired[bool | None]
    exclude_unlimited: NotRequired[bool | None]
    exclude_limited_upgradable: NotRequired[bool | None]
    exclude_limited_non_upgradable: NotRequired[bool | None]
    exclude_unique: NotRequired[bool | None]
    exclude_from_blockchain: NotRequired[bool | None]
    sort_by_price: NotRequired[bool | None]
    offset: NotRequired[str | None]
    limit: NotRequired[int | None]


class GetUserGiftsParams(TypedDict):
    user_id: int
    exclude_unlimited: NotRequired[bool | None]
    exclude_limited_upgradable: NotRequired[bool | None]
    exclude_limited_non_upgradable: NotRequired[bool | None]
    exclude_from_blockchain: NotRequired[bool | None]
    exclude_unique: NotRequired[bool | None]
    sort_by_price: NotRequired[bool | None]
    offset: NotRequired[str | None]
    limit: NotRequired[int | None]


class GetChatGiftsParams(TypedDict):
    chat_id: int | str
    exclude_unsaved: NotRequired[bool | None]
    exclude_saved: NotRequired[bool | None]
    exclude_unlimited: NotRequired[bool | None]
    exclude_limited_upgradable: NotRequired[bool | None]
    exclude_limited_non_upgradable: NotRequired[bool | None]
    exclude_from_blockchain: NotRequired[bool | None]
    exclude_unique: NotRequired[bool | None]
    sort_by_price: NotRequired[bool | None]
    offset: NotRequired[str | None]
    limit: NotRequired[int | None]


class GetUniqueGiftParams(TypedDict):
    name: str


class ConvertGiftToStarsParams(TypedDict):
    business_connection_id: str
    owned_gift_id: str


class UpgradeGiftParams(TypedDict):
    business_connection_id: str
    owned_gift_id: str
    keep_original_details: NotRequired[bool | None]
    star_count: NotRequired[int | None]


class TransferGiftParams(TypedDict):
    business_connection_id: str
    owned_gift_id: str
    new_owner_chat_id: int
    star_count: NotRequired[int | None]


class DeleteBusinessAccountGiftParams(TypedDict):
    business_connection_id: str
    owned_gift_id: str


class PostStoryParams(TypedDict):
    business_connection_id: str
    content: InputStoryContent
    active_period: int
    caption: NotRequired[str | None]
    parse_mode: NotRequired[ParseMode | None]
    caption_entities: NotRequired[list[MessageEntity] | None]
    areas: NotRequired[list[StoryArea] | None]
    post_to_chat_page: NotRequired[bool | None]
    protect_content: NotRequired[bool | None]


class RepostStoryParams(TypedDict):
    business_connection_id: str
    from_chat_id: int
    from_story_id: int
    active_period: int
    post_to_chat_page: NotRequired[bool | None]
    protect_content: NotRequired[bool | None]


class EditStoryParams(TypedDict):
    business_connection_id: str
    story_id: int
    content: InputStoryContent
    caption: NotRequired[str | None]
    parse_mode: NotRequired[ParseMode | None]
    caption_entities: NotRequired[list[MessageEntity] | None]
    areas: NotRequired[list[StoryArea] | None]


class DeleteStoryParams(TypedDict):
    business_connection_id: str
    story_id: int


class AnswerWebAppQueryParams(TypedDict):
    web_app_query_id: str
    result: InlineQueryResult


class SavePreparedInlineMessageParams(TypedDict):
    user_id: int
    result: InlineQueryResult
    allow_user_chats: NotRequired[bool | None]
    allow_bot_chats: NotRequired[bool | None]
    allow_group_chats: NotRequired[bool | None]
    allow_channel_chats: NotRequired[bool | None]


class SavePreparedKeyboardButtonParams(TypedDict):
    user_id: int
    button: KeyboardButton


class EditMessageTextParams(TypedDict):
    business_connection_id: NotRequired[str | None]
    chat_id: NotRequired[int | str | None]
    message_id: NotRequired[int | None]
    inline_message_id: NotRequired[str | None]
    text: NotRequired[str | None]
    parse_mode: NotRequired[ParseMode | None]
    entities: NotRequired[list[MessageEntity] | None]
    link_preview_options: NotRequired[LinkPreviewOptions | None]
    rich_message: NotRequired[InputRichMessage | None]
    reply_markup: NotRequired[InlineKeyboardMarkup | None]


class EditMessageCaptionParams(TypedDict):
    business_connection_id: NotRequired[str | None]
    chat_id: NotRequired[int | str | None]
    message_id: NotRequired[int | None]
    inline_message_id: NotRequired[str | None]
    caption: NotRequired[str | None]
    parse_mode: NotRequired[ParseMode | None]
    caption_entities: NotRequired[list[MessageEntity] | None]
    show_caption_above_media: NotRequired[bool | None]
    reply_markup: NotRequired[InlineKeyboardMarkup | None]


class EditMessageMediaParams(TypedDict):
    business_connection_id: NotRequired[str | None]
    chat_id: NotRequired[int | str | None]
    message_id: NotRequired[int | None]
    inline_message_id: NotRequired[str | None]
    media: InputMedia
    reply_markup: NotRequired[InlineKeyboardMarkup | None]


class EditMessageLiveLocationParams(TypedDict):
    business_connection_id: NotRequired[str | None]
    chat_id: NotRequired[int | str | None]
    message_id: NotRequired[int | None]
    inline_message_id: NotRequired[str | None]
    latitude: float
    longitude: float
    live_period: NotRequired[int | None]
    horizontal_accuracy: NotRequired[float | None]
    heading: NotRequired[int | None]
    proximity_alert_radius: NotRequired[int | None]
    reply_markup: NotRequired[InlineKeyboardMarkup | None]


class StopMessageLiveLocationParams(TypedDict):
    business_connection_id: NotRequired[str | None]
    chat_id: NotRequired[int | str | None]
    message_id: NotRequired[int | None]
    inline_message_id: NotRequired[str | None]
    reply_markup: NotRequired[InlineKeyboardMarkup | None]


class EditMessageChecklistParams(TypedDict):
    business_connection_id: str
    chat_id: int | str
    message_id: int
    checklist: InputChecklist
    reply_markup: NotRequired[InlineKeyboardMarkup | None]


class EditMessageWidgetDataParams(TypedDict):
    chat_id: NotRequired[int | str | None]
    message_id: NotRequired[int | None]
    inline_message_id: NotRequired[str | None]
    public_data: NotRequired[str | None]
    chat_data: NotRequired[str | None]


class EditSharedWidgetDataParams(TypedDict):
    widget_id: str
    public_data: str
    cache_time: NotRequired[int | None]


class EditMessageReplyMarkupParams(TypedDict):
    business_connection_id: NotRequired[str | None]
    chat_id: NotRequired[int | str | None]
    message_id: NotRequired[int | None]
    inline_message_id: NotRequired[str | None]
    reply_markup: NotRequired[InlineKeyboardMarkup | None]


class StopPollParams(TypedDict):
    business_connection_id: NotRequired[str | None]
    chat_id: int | str
    message_id: int
    reply_markup: NotRequired[InlineKeyboardMarkup | None]


class EditEphemeralMessageTextParams(TypedDict):
    chat_id: int | str
    receiver_user_id: int
    ephemeral_message_id: int
    text: NotRequired[str | None]
    parse_mode: NotRequired[ParseMode | None]
    entities: NotRequired[list[MessageEntity] | None]
    rich_message: NotRequired[InputRichMessage | None]
    link_preview_options: NotRequired[LinkPreviewOptions | None]
    reply_markup: NotRequired[InlineKeyboardMarkup | None]


class EditEphemeralMessageMediaParams(TypedDict):
    chat_id: int | str
    receiver_user_id: int
    ephemeral_message_id: int
    media: InputMedia
    reply_markup: NotRequired[InlineKeyboardMarkup | None]


class EditEphemeralMessageCaptionParams(TypedDict):
    chat_id: int | str
    receiver_user_id: int
    ephemeral_message_id: int
    caption: NotRequired[str | None]
    parse_mode: NotRequired[ParseMode | None]
    caption_entities: NotRequired[list[MessageEntity] | None]
    show_caption_above_media: NotRequired[bool | None]
    reply_markup: NotRequired[InlineKeyboardMarkup | None]


class EditEphemeralMessageReplyMarkupParams(TypedDict):
    chat_id: int | str
    receiver_user_id: int
    ephemeral_message_id: int
    reply_markup: NotRequired[InlineKeyboardMarkup | None]


class ApproveSuggestedPostParams(TypedDict):
    chat_id: int
    message_id: int
    send_date: NotRequired[int | None]


class DeclineSuggestedPostParams(TypedDict):
    chat_id: int
    message_id: int
    comment: NotRequired[str | None]


class DeleteMessageParams(TypedDict):
    chat_id: int | str
    message_id: int


class DeleteMessagesParams(TypedDict):
    chat_id: int | str
    message_ids: list[int]


class DeleteEphemeralMessageParams(TypedDict):
    chat_id: int | str
    receiver_user_id: int
    ephemeral_message_id: int


class DeleteMessageReactionParams(TypedDict):
    chat_id: int | str
    message_id: int
    user_id: NotRequired[int | None]
    actor_chat_id: NotRequired[int | None]


class DeleteAllMessageReactionsParams(TypedDict):
    chat_id: int | str
    user_id: NotRequired[int | None]
    actor_chat_id: NotRequired[int | None]


class SendStickerParams(TypedDict):
    business_connection_id: NotRequired[str | None]
    chat_id: NotRequired[int | str | None]
    message_thread_id: NotRequired[int | None]
    direct_messages_topic_id: NotRequired[int | None]
    ephemeral_message_parameters: NotRequired[EphemeralMessageParameters | None]
    sticker: InputFile | str
    emoji: NotRequired[str | None]
    disable_notification: NotRequired[bool | None]
    protect_content: NotRequired[bool | None]
    allow_paid_broadcast: NotRequired[bool | None]
    message_effect_id: NotRequired[str | None]
    suggested_post_parameters: NotRequired[SuggestedPostParameters | None]
    reply_parameters: NotRequired[ReplyParameters | None]
    reply_markup: NotRequired[
        InlineKeyboardMarkup
        | ReplyKeyboardMarkup
        | ReplyKeyboardRemove
        | ForceReply
        | None
    ]


class GetStickerSetParams(TypedDict):
    name: str


class GetCustomEmojiStickersParams(TypedDict):
    custom_emoji_ids: list[str]


class UploadStickerFileParams(TypedDict):
    user_id: int
    sticker: InputFile
    sticker_format: Literal["static", "animated", "video"]


class CreateNewStickerSetParams(TypedDict):
    user_id: int
    name: str
    title: str
    stickers: list[InputSticker]
    sticker_type: NotRequired[Literal["regular", "mask", "custom_emoji"] | None]
    needs_repainting: NotRequired[bool | None]


class AddStickerToSetParams(TypedDict):
    user_id: int
    name: str
    sticker: InputSticker


class SetStickerPositionInSetParams(TypedDict):
    sticker: str
    position: int


class DeleteStickerFromSetParams(TypedDict):
    sticker: str


class ReplaceStickerInSetParams(TypedDict):
    user_id: int
    name: str
    old_sticker: str
    sticker: InputSticker


class SetStickerEmojiListParams(TypedDict):
    sticker: str
    emoji_list: list[str]


class SetStickerKeywordsParams(TypedDict):
    sticker: str
    keywords: NotRequired[list[str] | None]


class SetStickerMaskPositionParams(TypedDict):
    sticker: str
    mask_position: NotRequired[MaskPosition | None]


class SetStickerSetTitleParams(TypedDict):
    name: str
    title: str


class SetStickerSetThumbnailParams(TypedDict):
    name: str
    user_id: int
    thumbnail: NotRequired[InputFile | str | None]
    format: Literal["static", "animated", "video"]


class SetCustomEmojiStickerSetThumbnailParams(TypedDict):
    name: str
    custom_emoji_id: NotRequired[str | None]


class DeleteStickerSetParams(TypedDict):
    name: str


class SendRichMessageParams(TypedDict):
    business_connection_id: NotRequired[str | None]
    chat_id: NotRequired[int | str | None]
    message_thread_id: NotRequired[int | None]
    direct_messages_topic_id: NotRequired[int | None]
    ephemeral_message_parameters: NotRequired[EphemeralMessageParameters | None]
    rich_message: InputRichMessage
    disable_notification: NotRequired[bool | None]
    protect_content: NotRequired[bool | None]
    allow_paid_broadcast: NotRequired[bool | None]
    message_effect_id: NotRequired[str | None]
    suggested_post_parameters: NotRequired[SuggestedPostParameters | None]
    reply_parameters: NotRequired[ReplyParameters | None]
    reply_markup: NotRequired[
        InlineKeyboardMarkup
        | ReplyKeyboardMarkup
        | ReplyKeyboardRemove
        | ForceReply
        | None
    ]


class SendRichMessageDraftParams(TypedDict):
    chat_id: int
    message_thread_id: NotRequired[int | None]
    draft_id: int
    rich_message: InputRichMessage
    can_stop: NotRequired[bool | None]
    keep_on_stop: NotRequired[bool | None]


class AnswerInlineQueryParams(TypedDict):
    inline_query_id: str
    results: list[InlineQueryResult]
    cache_time: NotRequired[int | None]
    is_personal: NotRequired[bool | None]
    next_offset: NotRequired[str | None]
    button: NotRequired[InlineQueryResultsButton | None]


class SendInvoiceParams(TypedDict):
    chat_id: int | str
    message_thread_id: NotRequired[int | None]
    direct_messages_topic_id: NotRequired[int | None]
    title: str
    description: str
    payload: str
    provider_token: NotRequired[str | None]
    currency: str
    prices: list[LabeledPrice]
    max_tip_amount: NotRequired[int | None]
    suggested_tip_amounts: NotRequired[list[int] | None]
    start_parameter: NotRequired[str | None]
    provider_data: NotRequired[str | None]
    photo_url: NotRequired[str | None]
    photo_size: NotRequired[int | None]
    photo_width: NotRequired[int | None]
    photo_height: NotRequired[int | None]
    need_name: NotRequired[bool | None]
    need_phone_number: NotRequired[bool | None]
    need_email: NotRequired[bool | None]
    need_shipping_address: NotRequired[bool | None]
    send_phone_number_to_provider: NotRequired[bool | None]
    send_email_to_provider: NotRequired[bool | None]
    is_flexible: NotRequired[bool | None]
    disable_notification: NotRequired[bool | None]
    protect_content: NotRequired[bool | None]
    allow_paid_broadcast: NotRequired[bool | None]
    message_effect_id: NotRequired[str | None]
    suggested_post_parameters: NotRequired[SuggestedPostParameters | None]
    reply_parameters: NotRequired[ReplyParameters | None]
    reply_markup: NotRequired[InlineKeyboardMarkup | None]


class CreateInvoiceLinkParams(TypedDict):
    business_connection_id: NotRequired[str | None]
    title: str
    description: str
    payload: str
    provider_token: NotRequired[str | None]
    currency: str
    prices: list[LabeledPrice]
    subscription_period: NotRequired[int | None]
    max_tip_amount: NotRequired[int | None]
    suggested_tip_amounts: NotRequired[list[int] | None]
    provider_data: NotRequired[str | None]
    photo_url: NotRequired[str | None]
    photo_size: NotRequired[int | None]
    photo_width: NotRequired[int | None]
    photo_height: NotRequired[int | None]
    need_name: NotRequired[bool | None]
    need_phone_number: NotRequired[bool | None]
    need_email: NotRequired[bool | None]
    need_shipping_address: NotRequired[bool | None]
    send_phone_number_to_provider: NotRequired[bool | None]
    send_email_to_provider: NotRequired[bool | None]
    is_flexible: NotRequired[bool | None]


class AnswerShippingQueryParams(TypedDict):
    shipping_query_id: str
    ok: bool
    shipping_options: NotRequired[list[ShippingOption] | None]
    error_message: NotRequired[str | None]


class AnswerPreCheckoutQueryParams(TypedDict):
    pre_checkout_query_id: str
    ok: bool
    error_message: NotRequired[str | None]


class GetStarTransactionsParams(TypedDict):
    offset: NotRequired[int | None]
    limit: NotRequired[int | None]


class RefundStarPaymentParams(TypedDict):
    user_id: int
    telegram_payment_charge_id: str


class EditUserStarSubscriptionParams(TypedDict):
    user_id: int
    telegram_payment_charge_id: str
    is_canceled: bool


class SetPassportDataErrorsParams(TypedDict):
    user_id: int
    errors: list[PassportElementError]


class SendGameParams(TypedDict):
    business_connection_id: NotRequired[str | None]
    chat_id: int | str
    message_thread_id: NotRequired[int | None]
    game_short_name: str
    disable_notification: NotRequired[bool | None]
    protect_content: NotRequired[bool | None]
    allow_paid_broadcast: NotRequired[bool | None]
    message_effect_id: NotRequired[str | None]
    reply_parameters: NotRequired[ReplyParameters | None]
    reply_markup: NotRequired[InlineKeyboardMarkup | None]


class SetGameScoreParams(TypedDict):
    user_id: int
    score: int
    force: NotRequired[bool | None]
    disable_edit_message: NotRequired[bool | None]
    chat_id: NotRequired[int | None]
    message_id: NotRequired[int | None]
    inline_message_id: NotRequired[str | None]


class GetGameHighScoresParams(TypedDict):
    user_id: int
    chat_id: NotRequired[int | None]
    message_id: NotRequired[int | None]
    inline_message_id: NotRequired[str | None]
