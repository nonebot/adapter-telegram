from typing import Literal

from .model import (
    File,
    Poll,
    Gifts,
    Story,
    Update,
    BotName,
    Message,
    Sticker,
    InputFile,
    MessageId,
    ParseMode,
    StoryArea,
    BotCommand,
    ChatMember,
    ForceReply,
    ForumTopic,
    InputMedia,
    MenuButton,
    OwnedGifts,
    StarAmount,
    StickerSet,
    UniqueGift,
    BotFullInfo,
    WebhookInfo,
    ChatFullInfo,
    InputSticker,
    LabeledPrice,
    MaskPosition,
    ReactionType,
    GameHighScore,
    MessageEntity,
    BotDescription,
    ChatInviteLink,
    InputChecklist,
    InputPaidMedia,
    InputPollMedia,
    KeyboardButton,
    ShippingOption,
    UserChatBoosts,
    BotCommandScope,
    ChatPermissions,
    InputMediaAudio,
    InputMediaPhoto,
    InputMediaVideo,
    InputPollOption,
    ReplyParameters,
    InputRichMessage,
    SentGuestMessage,
    StarTransactions,
    AcceptedGiftTypes,
    BotAccessSettings,
    InlineQueryResult,
    InputProfilePhoto,
    InputStoryContent,
    SentWebAppMessage,
    UserProfileAudios,
    UserProfilePhotos,
    BusinessConnection,
    InputMediaDocument,
    LinkPreviewOptions,
    BotShortDescription,
    InputMediaLivePhoto,
    ReplyKeyboardMarkup,
    ReplyKeyboardRemove,
    InlineKeyboardMarkup,
    PassportElementError,
    PreparedInlineMessage,
    PreparedKeyboardButton,
    ChatAdministratorRights,
    ChatShareThemeBackdrops,
    SuggestedPostParameters,
    InlineQueryResultsButton,
    EphemeralMessageParameters,
)


class API:
    async def get_updates(
        self,
        *,
        offset: int | None = None,
        limit: int | None = None,
        timeout: int | None = None,  # noqa: ASYNC109 - Telegram long polling parameter
        allowed_updates: list[str] | None = None,
    ) -> list[Update]: ...

    async def set_webhook(
        self,
        *,
        url: str,
        certificate: InputFile | None = None,
        ip_address: str | None = None,
        max_connections: int | None = None,
        allowed_updates: list[str] | None = None,
        drop_pending_updates: bool | None = None,
        secret_token: str | None = None,
    ) -> Literal[True]: ...

    async def delete_webhook(
        self, *, drop_pending_updates: bool | None = None
    ) -> Literal[True]: ...

    async def get_webhook_info(self) -> WebhookInfo: ...

    async def get_me(self) -> BotFullInfo: ...

    async def log_out(self) -> Literal[True]: ...

    async def close(self) -> Literal[True]: ...

    async def send_message(
        self,
        *,
        business_connection_id: str | None = None,
        chat_id: int | str | None = None,
        message_thread_id: int | None = None,
        direct_messages_topic_id: int | None = None,
        ephemeral_message_parameters: EphemeralMessageParameters | None = None,
        text: str,
        parse_mode: ParseMode | None = None,
        entities: list[MessageEntity] | None = None,
        link_preview_options: LinkPreviewOptions | None = None,
        disable_notification: bool | None = None,
        protect_content: bool | None = None,
        allow_paid_broadcast: bool | None = None,
        message_effect_id: str | None = None,
        suggested_post_parameters: SuggestedPostParameters | None = None,
        reply_parameters: ReplyParameters | None = None,
        reply_markup: InlineKeyboardMarkup
        | ReplyKeyboardMarkup
        | ReplyKeyboardRemove
        | ForceReply
        | None = None,
    ) -> Message: ...

    async def forward_message(
        self,
        *,
        chat_id: int | str,
        message_thread_id: int | None = None,
        direct_messages_topic_id: int | None = None,
        from_chat_id: int | str,
        video_start_timestamp: int | None = None,
        disable_notification: bool | None = None,
        protect_content: bool | None = None,
        message_effect_id: str | None = None,
        suggested_post_parameters: SuggestedPostParameters | None = None,
        message_id: int,
    ) -> Message: ...

    async def forward_messages(
        self,
        *,
        chat_id: int | str,
        message_thread_id: int | None = None,
        direct_messages_topic_id: int | None = None,
        from_chat_id: int | str,
        message_ids: list[int],
        disable_notification: bool | None = None,
        protect_content: bool | None = None,
    ) -> list[MessageId]: ...

    async def copy_message(
        self,
        *,
        chat_id: int | str,
        message_thread_id: int | None = None,
        direct_messages_topic_id: int | None = None,
        from_chat_id: int | str,
        message_id: int,
        video_start_timestamp: int | None = None,
        caption: str | None = None,
        parse_mode: ParseMode | None = None,
        caption_entities: list[MessageEntity] | None = None,
        show_caption_above_media: bool | None = None,
        disable_notification: bool | None = None,
        protect_content: bool | None = None,
        allow_paid_broadcast: bool | None = None,
        message_effect_id: str | None = None,
        suggested_post_parameters: SuggestedPostParameters | None = None,
        reply_parameters: ReplyParameters | None = None,
        reply_markup: InlineKeyboardMarkup
        | ReplyKeyboardMarkup
        | ReplyKeyboardRemove
        | ForceReply
        | None = None,
    ) -> MessageId: ...

    async def copy_messages(
        self,
        *,
        chat_id: int | str,
        message_thread_id: int | None = None,
        direct_messages_topic_id: int | None = None,
        from_chat_id: int | str,
        message_ids: list[int],
        disable_notification: bool | None = None,
        protect_content: bool | None = None,
        remove_caption: bool | None = None,
    ) -> list[MessageId]: ...

    async def send_photo(
        self,
        *,
        business_connection_id: str | None = None,
        chat_id: int | str | None = None,
        message_thread_id: int | None = None,
        direct_messages_topic_id: int | None = None,
        ephemeral_message_parameters: EphemeralMessageParameters | None = None,
        photo: InputFile | str,
        caption: str | None = None,
        parse_mode: ParseMode | None = None,
        caption_entities: list[MessageEntity] | None = None,
        show_caption_above_media: bool | None = None,
        has_spoiler: bool | None = None,
        disable_notification: bool | None = None,
        protect_content: bool | None = None,
        allow_paid_broadcast: bool | None = None,
        message_effect_id: str | None = None,
        suggested_post_parameters: SuggestedPostParameters | None = None,
        reply_parameters: ReplyParameters | None = None,
        reply_markup: InlineKeyboardMarkup
        | ReplyKeyboardMarkup
        | ReplyKeyboardRemove
        | ForceReply
        | None = None,
    ) -> Message: ...

    async def send_live_photo(
        self,
        *,
        business_connection_id: str | None = None,
        chat_id: int | str | None = None,
        message_thread_id: int | None = None,
        direct_messages_topic_id: int | None = None,
        ephemeral_message_parameters: EphemeralMessageParameters | None = None,
        live_photo: InputFile | str,
        photo: InputFile | str,
        caption: str | None = None,
        parse_mode: ParseMode | None = None,
        caption_entities: list[MessageEntity] | None = None,
        show_caption_above_media: bool | None = None,
        has_spoiler: bool | None = None,
        disable_notification: bool | None = None,
        protect_content: bool | None = None,
        allow_paid_broadcast: bool | None = None,
        message_effect_id: str | None = None,
        suggested_post_parameters: SuggestedPostParameters | None = None,
        reply_parameters: ReplyParameters | None = None,
        reply_markup: InlineKeyboardMarkup
        | ReplyKeyboardMarkup
        | ReplyKeyboardRemove
        | ForceReply
        | None = None,
    ) -> Message: ...

    async def send_audio(
        self,
        *,
        business_connection_id: str | None = None,
        chat_id: int | str | None = None,
        message_thread_id: int | None = None,
        direct_messages_topic_id: int | None = None,
        ephemeral_message_parameters: EphemeralMessageParameters | None = None,
        audio: InputFile | str,
        caption: str | None = None,
        parse_mode: ParseMode | None = None,
        caption_entities: list[MessageEntity] | None = None,
        duration: int | None = None,
        performer: str | None = None,
        title: str | None = None,
        thumbnail: InputFile | str | None = None,
        disable_notification: bool | None = None,
        protect_content: bool | None = None,
        allow_paid_broadcast: bool | None = None,
        message_effect_id: str | None = None,
        suggested_post_parameters: SuggestedPostParameters | None = None,
        reply_parameters: ReplyParameters | None = None,
        reply_markup: InlineKeyboardMarkup
        | ReplyKeyboardMarkup
        | ReplyKeyboardRemove
        | ForceReply
        | None = None,
    ) -> Message: ...

    async def send_document(
        self,
        *,
        business_connection_id: str | None = None,
        chat_id: int | str | None = None,
        message_thread_id: int | None = None,
        direct_messages_topic_id: int | None = None,
        ephemeral_message_parameters: EphemeralMessageParameters | None = None,
        document: InputFile | str,
        thumbnail: InputFile | str | None = None,
        caption: str | None = None,
        parse_mode: ParseMode | None = None,
        caption_entities: list[MessageEntity] | None = None,
        disable_content_type_detection: bool | None = None,
        disable_notification: bool | None = None,
        protect_content: bool | None = None,
        allow_paid_broadcast: bool | None = None,
        message_effect_id: str | None = None,
        suggested_post_parameters: SuggestedPostParameters | None = None,
        reply_parameters: ReplyParameters | None = None,
        reply_markup: InlineKeyboardMarkup
        | ReplyKeyboardMarkup
        | ReplyKeyboardRemove
        | ForceReply
        | None = None,
    ) -> Message: ...

    async def send_video(
        self,
        *,
        business_connection_id: str | None = None,
        chat_id: int | str | None = None,
        message_thread_id: int | None = None,
        direct_messages_topic_id: int | None = None,
        ephemeral_message_parameters: EphemeralMessageParameters | None = None,
        video: InputFile | str,
        duration: int | None = None,
        width: int | None = None,
        height: int | None = None,
        thumbnail: InputFile | str | None = None,
        cover: InputFile | str | None = None,
        start_timestamp: int | None = None,
        caption: str | None = None,
        parse_mode: ParseMode | None = None,
        caption_entities: list[MessageEntity] | None = None,
        show_caption_above_media: bool | None = None,
        has_spoiler: bool | None = None,
        supports_streaming: bool | None = None,
        disable_notification: bool | None = None,
        protect_content: bool | None = None,
        allow_paid_broadcast: bool | None = None,
        message_effect_id: str | None = None,
        suggested_post_parameters: SuggestedPostParameters | None = None,
        reply_parameters: ReplyParameters | None = None,
        reply_markup: InlineKeyboardMarkup
        | ReplyKeyboardMarkup
        | ReplyKeyboardRemove
        | ForceReply
        | None = None,
    ) -> Message: ...

    async def send_animation(
        self,
        *,
        business_connection_id: str | None = None,
        chat_id: int | str | None = None,
        message_thread_id: int | None = None,
        direct_messages_topic_id: int | None = None,
        ephemeral_message_parameters: EphemeralMessageParameters | None = None,
        animation: InputFile | str,
        duration: int | None = None,
        width: int | None = None,
        height: int | None = None,
        thumbnail: InputFile | str | None = None,
        caption: str | None = None,
        parse_mode: ParseMode | None = None,
        caption_entities: list[MessageEntity] | None = None,
        show_caption_above_media: bool | None = None,
        has_spoiler: bool | None = None,
        disable_notification: bool | None = None,
        protect_content: bool | None = None,
        allow_paid_broadcast: bool | None = None,
        message_effect_id: str | None = None,
        suggested_post_parameters: SuggestedPostParameters | None = None,
        reply_parameters: ReplyParameters | None = None,
        reply_markup: InlineKeyboardMarkup
        | ReplyKeyboardMarkup
        | ReplyKeyboardRemove
        | ForceReply
        | None = None,
    ) -> Message: ...

    async def send_voice(
        self,
        *,
        business_connection_id: str | None = None,
        chat_id: int | str | None = None,
        message_thread_id: int | None = None,
        direct_messages_topic_id: int | None = None,
        ephemeral_message_parameters: EphemeralMessageParameters | None = None,
        voice: InputFile | str,
        caption: str | None = None,
        parse_mode: ParseMode | None = None,
        caption_entities: list[MessageEntity] | None = None,
        duration: int | None = None,
        disable_notification: bool | None = None,
        protect_content: bool | None = None,
        allow_paid_broadcast: bool | None = None,
        message_effect_id: str | None = None,
        suggested_post_parameters: SuggestedPostParameters | None = None,
        reply_parameters: ReplyParameters | None = None,
        reply_markup: InlineKeyboardMarkup
        | ReplyKeyboardMarkup
        | ReplyKeyboardRemove
        | ForceReply
        | None = None,
    ) -> Message: ...

    async def send_video_note(
        self,
        *,
        business_connection_id: str | None = None,
        chat_id: int | str | None = None,
        message_thread_id: int | None = None,
        direct_messages_topic_id: int | None = None,
        ephemeral_message_parameters: EphemeralMessageParameters | None = None,
        video_note: InputFile | str,
        duration: int | None = None,
        length: int | None = None,
        thumbnail: InputFile | str | None = None,
        disable_notification: bool | None = None,
        protect_content: bool | None = None,
        allow_paid_broadcast: bool | None = None,
        message_effect_id: str | None = None,
        suggested_post_parameters: SuggestedPostParameters | None = None,
        reply_parameters: ReplyParameters | None = None,
        reply_markup: InlineKeyboardMarkup
        | ReplyKeyboardMarkup
        | ReplyKeyboardRemove
        | ForceReply
        | None = None,
    ) -> Message: ...

    async def send_widget(
        self,
        *,
        chat_id: int | str,
        message_thread_id: int | None = None,
        html: str,
        width: int | None = None,
        height: int | None = None,
        public_data: str | None = None,
        chat_data: str | None = None,
        caption: str | None = None,
        parse_mode: ParseMode | None = None,
        caption_entities: list[MessageEntity] | None = None,
        show_caption_above_media: bool | None = None,
        allow_queries: bool | None = None,
        is_shared: bool | None = None,
        disable_notification: bool | None = None,
        protect_content: bool | None = None,
        allow_paid_broadcast: bool | None = None,
        message_effect_id: str | None = None,
        reply_parameters: ReplyParameters | None = None,
        reply_markup: InlineKeyboardMarkup
        | ReplyKeyboardMarkup
        | ReplyKeyboardRemove
        | ForceReply
        | None = None,
    ) -> Message: ...

    async def send_shared_widget(
        self,
        *,
        chat_id: int | str,
        message_thread_id: int | None = None,
        widget_id: str,
        chat_data: str | None = None,
        caption: str | None = None,
        parse_mode: ParseMode | None = None,
        caption_entities: list[MessageEntity] | None = None,
        show_caption_above_media: bool | None = None,
        disable_notification: bool | None = None,
        protect_content: bool | None = None,
        allow_paid_broadcast: bool | None = None,
        message_effect_id: str | None = None,
        reply_parameters: ReplyParameters | None = None,
        reply_markup: InlineKeyboardMarkup
        | ReplyKeyboardMarkup
        | ReplyKeyboardRemove
        | ForceReply
        | None = None,
    ) -> Message: ...

    async def send_paid_media(
        self,
        *,
        business_connection_id: str | None = None,
        chat_id: int | str,
        message_thread_id: int | None = None,
        direct_messages_topic_id: int | None = None,
        star_count: int,
        media: list[InputPaidMedia],
        payload: str | None = None,
        caption: str | None = None,
        parse_mode: ParseMode | None = None,
        caption_entities: list[MessageEntity] | None = None,
        show_caption_above_media: bool | None = None,
        disable_notification: bool | None = None,
        protect_content: bool | None = None,
        allow_paid_broadcast: bool | None = None,
        suggested_post_parameters: SuggestedPostParameters | None = None,
        reply_parameters: ReplyParameters | None = None,
        reply_markup: InlineKeyboardMarkup
        | ReplyKeyboardMarkup
        | ReplyKeyboardRemove
        | ForceReply
        | None = None,
    ) -> Message: ...

    async def send_media_group(
        self,
        *,
        business_connection_id: str | None = None,
        chat_id: int | str,
        message_thread_id: int | None = None,
        direct_messages_topic_id: int | None = None,
        media: list[
            InputMediaAudio
            | InputMediaDocument
            | InputMediaLivePhoto
            | InputMediaPhoto
            | InputMediaVideo
        ],
        disable_notification: bool | None = None,
        protect_content: bool | None = None,
        allow_paid_broadcast: bool | None = None,
        message_effect_id: str | None = None,
        reply_parameters: ReplyParameters | None = None,
    ) -> list[Message]: ...

    async def send_location(
        self,
        *,
        business_connection_id: str | None = None,
        chat_id: int | str | None = None,
        message_thread_id: int | None = None,
        direct_messages_topic_id: int | None = None,
        ephemeral_message_parameters: EphemeralMessageParameters | None = None,
        latitude: float,
        longitude: float,
        horizontal_accuracy: float | None = None,
        live_period: int | None = None,
        heading: int | None = None,
        proximity_alert_radius: int | None = None,
        disable_notification: bool | None = None,
        protect_content: bool | None = None,
        allow_paid_broadcast: bool | None = None,
        message_effect_id: str | None = None,
        suggested_post_parameters: SuggestedPostParameters | None = None,
        reply_parameters: ReplyParameters | None = None,
        reply_markup: InlineKeyboardMarkup
        | ReplyKeyboardMarkup
        | ReplyKeyboardRemove
        | ForceReply
        | None = None,
    ) -> Message: ...

    async def send_venue(
        self,
        *,
        business_connection_id: str | None = None,
        chat_id: int | str | None = None,
        message_thread_id: int | None = None,
        direct_messages_topic_id: int | None = None,
        ephemeral_message_parameters: EphemeralMessageParameters | None = None,
        latitude: float,
        longitude: float,
        title: str,
        address: str,
        foursquare_id: str | None = None,
        foursquare_type: str | None = None,
        google_place_id: str | None = None,
        google_place_type: str | None = None,
        disable_notification: bool | None = None,
        protect_content: bool | None = None,
        allow_paid_broadcast: bool | None = None,
        message_effect_id: str | None = None,
        suggested_post_parameters: SuggestedPostParameters | None = None,
        reply_parameters: ReplyParameters | None = None,
        reply_markup: InlineKeyboardMarkup
        | ReplyKeyboardMarkup
        | ReplyKeyboardRemove
        | ForceReply
        | None = None,
    ) -> Message: ...

    async def send_contact(
        self,
        *,
        business_connection_id: str | None = None,
        chat_id: int | str | None = None,
        message_thread_id: int | None = None,
        direct_messages_topic_id: int | None = None,
        ephemeral_message_parameters: EphemeralMessageParameters | None = None,
        phone_number: str,
        first_name: str,
        last_name: str | None = None,
        vcard: str | None = None,
        disable_notification: bool | None = None,
        protect_content: bool | None = None,
        allow_paid_broadcast: bool | None = None,
        message_effect_id: str | None = None,
        suggested_post_parameters: SuggestedPostParameters | None = None,
        reply_parameters: ReplyParameters | None = None,
        reply_markup: InlineKeyboardMarkup
        | ReplyKeyboardMarkup
        | ReplyKeyboardRemove
        | ForceReply
        | None = None,
    ) -> Message: ...

    async def send_poll(
        self,
        *,
        business_connection_id: str | None = None,
        chat_id: int | str,
        message_thread_id: int | None = None,
        question: str,
        question_parse_mode: ParseMode | None = None,
        question_entities: list[MessageEntity] | None = None,
        options: list[InputPollOption],
        is_anonymous: bool | None = None,
        type: Literal["quiz", "regular"] | None = None,
        allows_multiple_answers: bool | None = None,
        allows_revoting: bool | None = None,
        shuffle_options: bool | None = None,
        allow_adding_options: bool | None = None,
        hide_results_until_closes: bool | None = None,
        members_only: bool | None = None,
        country_codes: list[str] | None = None,
        correct_option_ids: list[int] | None = None,
        explanation: str | None = None,
        explanation_parse_mode: ParseMode | None = None,
        explanation_entities: list[MessageEntity] | None = None,
        explanation_media: InputPollMedia | None = None,
        open_period: int | None = None,
        close_date: int | None = None,
        is_closed: bool | None = None,
        description: str | None = None,
        description_parse_mode: ParseMode | None = None,
        description_entities: list[MessageEntity] | None = None,
        media: InputPollMedia | None = None,
        disable_notification: bool | None = None,
        protect_content: bool | None = None,
        allow_paid_broadcast: bool | None = None,
        message_effect_id: str | None = None,
        reply_parameters: ReplyParameters | None = None,
        reply_markup: InlineKeyboardMarkup
        | ReplyKeyboardMarkup
        | ReplyKeyboardRemove
        | ForceReply
        | None = None,
    ) -> Message: ...

    async def send_checklist(
        self,
        *,
        business_connection_id: str,
        chat_id: int | str,
        checklist: InputChecklist,
        disable_notification: bool | None = None,
        protect_content: bool | None = None,
        message_effect_id: str | None = None,
        reply_parameters: ReplyParameters | None = None,
        reply_markup: InlineKeyboardMarkup | None = None,
    ) -> Message: ...

    async def send_dice(
        self,
        *,
        business_connection_id: str | None = None,
        chat_id: int | str,
        message_thread_id: int | None = None,
        direct_messages_topic_id: int | None = None,
        emoji: Literal["🎲", "🎯", "🏀", "⚽", "🎳", "🎰"] | None = None,
        disable_notification: bool | None = None,
        protect_content: bool | None = None,
        allow_paid_broadcast: bool | None = None,
        message_effect_id: str | None = None,
        suggested_post_parameters: SuggestedPostParameters | None = None,
        reply_parameters: ReplyParameters | None = None,
        reply_markup: InlineKeyboardMarkup
        | ReplyKeyboardMarkup
        | ReplyKeyboardRemove
        | ForceReply
        | None = None,
    ) -> Message: ...

    async def send_message_draft(
        self,
        *,
        chat_id: int,
        message_thread_id: int | None = None,
        draft_id: int,
        text: str | None = None,
        parse_mode: ParseMode | None = None,
        entities: list[MessageEntity] | None = None,
        can_stop: bool | None = None,
        keep_on_stop: bool | None = None,
    ) -> Literal[True]: ...

    async def send_chat_action(
        self,
        *,
        business_connection_id: str | None = None,
        chat_id: int | str,
        message_thread_id: int | None = None,
        action: Literal[
            "typing",
            "upload_photo",
            "record_video",
            "upload_video",
            "record_voice",
            "upload_voice",
            "upload_document",
            "choose_sticker",
            "find_location",
            "record_video_note",
            "upload_video_note",
        ],
    ) -> Literal[True]: ...

    async def set_message_reaction(
        self,
        *,
        chat_id: int | str,
        message_id: int,
        reaction: list[ReactionType] | None = None,
        is_big: bool | None = None,
    ) -> Literal[True]: ...

    async def get_user_profile_photos(
        self, *, user_id: int, offset: int | None = None, limit: int | None = None
    ) -> UserProfilePhotos: ...

    async def get_user_profile_audios(
        self, *, user_id: int, offset: int | None = None, limit: int | None = None
    ) -> UserProfileAudios: ...

    async def set_user_emoji_status(
        self,
        *,
        user_id: int,
        emoji_status_custom_emoji_id: str | None = None,
        emoji_status_expiration_date: int | None = None,
    ) -> Literal[True]: ...

    async def get_file(self, *, file_id: str) -> File: ...

    async def ban_chat_member(
        self,
        *,
        chat_id: int | str,
        user_id: int,
        until_date: int | None = None,
        revoke_messages: bool | None = None,
    ) -> Literal[True]: ...

    async def unban_chat_member(
        self, *, chat_id: int | str, user_id: int, only_if_banned: bool | None = None
    ) -> Literal[True]: ...

    async def restrict_chat_member(
        self,
        *,
        chat_id: int | str,
        user_id: int,
        permissions: ChatPermissions,
        use_independent_chat_permissions: bool | None = None,
        until_date: int | None = None,
    ) -> Literal[True]: ...

    async def promote_chat_member(
        self,
        *,
        chat_id: int | str,
        user_id: int,
        is_anonymous: bool | None = None,
        can_manage_chat: bool | None = None,
        can_delete_messages: bool | None = None,
        can_manage_video_chats: bool | None = None,
        can_restrict_members: bool | None = None,
        can_promote_members: bool | None = None,
        can_change_info: bool | None = None,
        can_invite_users: bool | None = None,
        can_post_stories: bool | None = None,
        can_edit_stories: bool | None = None,
        can_delete_stories: bool | None = None,
        can_post_messages: bool | None = None,
        can_edit_messages: bool | None = None,
        can_pin_messages: bool | None = None,
        can_manage_topics: bool | None = None,
        can_manage_direct_messages: bool | None = None,
        can_manage_tags: bool | None = None,
        can_send_welcome_messages: bool | None = None,
    ) -> Literal[True]: ...

    async def set_chat_administrator_custom_title(
        self, *, chat_id: int | str, user_id: int, custom_title: str
    ) -> Literal[True]: ...

    async def set_chat_member_tag(
        self, *, chat_id: int | str, user_id: int, tag: str | None = None
    ) -> Literal[True]: ...

    async def ban_chat_sender_chat(
        self, *, chat_id: int | str, sender_chat_id: int
    ) -> Literal[True]: ...

    async def unban_chat_sender_chat(
        self, *, chat_id: int | str, sender_chat_id: int
    ) -> Literal[True]: ...

    async def set_chat_permissions(
        self,
        *,
        chat_id: int | str,
        permissions: ChatPermissions,
        use_independent_chat_permissions: bool | None = None,
    ) -> Literal[True]: ...

    async def export_chat_invite_link(self, *, chat_id: int | str) -> str: ...

    async def create_chat_invite_link(
        self,
        *,
        chat_id: int | str,
        name: str | None = None,
        expire_date: int | None = None,
        member_limit: int | None = None,
        creates_join_request: bool | None = None,
    ) -> ChatInviteLink: ...

    async def edit_chat_invite_link(
        self,
        *,
        chat_id: int | str,
        invite_link: str,
        name: str | None = None,
        expire_date: int | None = None,
        member_limit: int | None = None,
        creates_join_request: bool | None = None,
    ) -> ChatInviteLink: ...

    async def create_chat_subscription_invite_link(
        self,
        *,
        chat_id: int | str,
        name: str | None = None,
        subscription_period: int,
        subscription_price: int,
    ) -> ChatInviteLink: ...

    async def edit_chat_subscription_invite_link(
        self, *, chat_id: int | str, invite_link: str, name: str | None = None
    ) -> ChatInviteLink: ...

    async def revoke_chat_invite_link(
        self, *, chat_id: int | str, invite_link: str
    ) -> ChatInviteLink: ...

    async def approve_chat_join_request(
        self, *, chat_id: int | str, user_id: int
    ) -> Literal[True]: ...

    async def decline_chat_join_request(
        self, *, chat_id: int | str, user_id: int
    ) -> Literal[True]: ...

    async def answer_chat_join_request_query(
        self,
        *,
        chat_join_request_query_id: str,
        result: Literal["approve", "decline", "queue"],
    ) -> Literal[True]: ...

    async def send_chat_join_request_web_app(
        self, *, chat_join_request_query_id: str, web_app_url: str
    ) -> Literal[True]: ...

    async def set_chat_photo(
        self, *, chat_id: int | str, photo: InputFile
    ) -> Literal[True]: ...

    async def delete_chat_photo(self, *, chat_id: int | str) -> Literal[True]: ...

    async def set_chat_title(
        self, *, chat_id: int | str, title: str
    ) -> Literal[True]: ...

    async def set_chat_description(
        self, *, chat_id: int | str, description: str | None = None
    ) -> Literal[True]: ...

    async def pin_chat_message(
        self,
        *,
        business_connection_id: str | None = None,
        chat_id: int | str,
        message_id: int,
        disable_notification: bool | None = None,
    ) -> Literal[True]: ...

    async def unpin_chat_message(
        self,
        *,
        business_connection_id: str | None = None,
        chat_id: int | str,
        message_id: int | None = None,
    ) -> Literal[True]: ...

    async def unpin_all_chat_messages(self, *, chat_id: int | str) -> Literal[True]: ...

    async def leave_chat(self, *, chat_id: int | str) -> Literal[True]: ...

    async def get_chat(self, *, chat_id: int | str) -> ChatFullInfo: ...

    async def get_chat_administrators(
        self, *, chat_id: int | str, return_bots: bool | None = None
    ) -> list[ChatMember]: ...

    async def get_chat_member_count(self, *, chat_id: int | str) -> int: ...

    async def get_chat_member(
        self, *, chat_id: int | str, user_id: int
    ) -> ChatMember: ...

    async def get_chat_share_theme_backdrops(self) -> ChatShareThemeBackdrops: ...

    async def get_user_personal_chat_messages(
        self, *, user_id: int, limit: int
    ) -> list[Message]: ...

    async def set_chat_sticker_set(
        self, *, chat_id: int | str, sticker_set_name: str
    ) -> Literal[True]: ...

    async def delete_chat_sticker_set(self, *, chat_id: int | str) -> Literal[True]: ...

    async def get_forum_topic_icon_stickers(self) -> list[Sticker]: ...

    async def create_forum_topic(
        self,
        *,
        chat_id: int | str,
        name: str,
        icon_color: int | None = None,
        icon_custom_emoji_id: str | None = None,
    ) -> ForumTopic: ...

    async def edit_forum_topic(
        self,
        *,
        chat_id: int | str,
        message_thread_id: int,
        name: str | None = None,
        icon_custom_emoji_id: str | None = None,
    ) -> Literal[True]: ...

    async def close_forum_topic(
        self, *, chat_id: int | str, message_thread_id: int
    ) -> Literal[True]: ...

    async def reopen_forum_topic(
        self, *, chat_id: int | str, message_thread_id: int
    ) -> Literal[True]: ...

    async def delete_forum_topic(
        self, *, chat_id: int | str, message_thread_id: int
    ) -> Literal[True]: ...

    async def unpin_all_forum_topic_messages(
        self, *, chat_id: int | str, message_thread_id: int
    ) -> Literal[True]: ...

    async def edit_general_forum_topic(
        self, *, chat_id: int | str, name: str
    ) -> Literal[True]: ...

    async def close_general_forum_topic(
        self, *, chat_id: int | str
    ) -> Literal[True]: ...

    async def reopen_general_forum_topic(
        self, *, chat_id: int | str
    ) -> Literal[True]: ...

    async def hide_general_forum_topic(
        self, *, chat_id: int | str
    ) -> Literal[True]: ...

    async def unhide_general_forum_topic(
        self, *, chat_id: int | str
    ) -> Literal[True]: ...

    async def unpin_all_general_forum_topic_messages(
        self, *, chat_id: int | str
    ) -> Literal[True]: ...

    async def answer_callback_query(
        self,
        *,
        callback_query_id: str,
        text: str | None = None,
        show_alert: bool | None = None,
        url: str | None = None,
        cache_time: int | None = None,
    ) -> Literal[True]: ...

    async def answer_widget_query(
        self, *, widget_query_id: str, data: str | None = None
    ) -> Literal[True]: ...

    async def answer_guest_query(
        self, *, guest_query_id: str, result: InlineQueryResult
    ) -> SentGuestMessage: ...

    async def get_user_chat_boosts(
        self, *, chat_id: int | str, user_id: int
    ) -> UserChatBoosts: ...

    async def get_business_connection(
        self, *, business_connection_id: str
    ) -> BusinessConnection: ...

    async def get_managed_bot_token(self, *, user_id: int) -> str: ...

    async def replace_managed_bot_token(self, *, user_id: int) -> str: ...

    async def get_managed_bot_access_settings(
        self, *, user_id: int
    ) -> BotAccessSettings: ...

    async def set_managed_bot_access_settings(
        self,
        *,
        user_id: int,
        is_access_restricted: bool,
        added_user_ids: list[int] | None = None,
    ) -> Literal[True]: ...

    async def set_my_settings(
        self,
        *,
        supports_inline_queries: bool | None = None,
        inline_query_placeholder: str | None = None,
        needs_inline_query_location: bool | None = None,
        inline_feedback_share_denominator: int | None = None,
        can_join_groups: bool | None = None,
        can_read_all_group_messages: bool | None = None,
        can_connect_to_business: bool | None = None,
        can_manage_bots: bool | None = None,
        supports_guest_queries: bool | None = None,
        supports_join_request_queries: bool | None = None,
        has_topics_enabled: bool | None = None,
        allows_users_to_create_topics: bool | None = None,
        has_topic_sidebar: bool | None = None,
        can_communicate_with_bots: bool | None = None,
        callback_query_mode: Literal["default", "auto", "inline"] | None = None,
    ) -> Literal[True]: ...

    async def set_my_commands(
        self,
        *,
        commands: list[BotCommand],
        scope: BotCommandScope | None = None,
        language_code: str | None = None,
    ) -> Literal[True]: ...

    async def delete_my_commands(
        self, *, scope: BotCommandScope | None = None, language_code: str | None = None
    ) -> Literal[True]: ...

    async def get_my_commands(
        self, *, scope: BotCommandScope | None = None, language_code: str | None = None
    ) -> list[BotCommand]: ...

    async def set_my_name(
        self, *, name: str | None = None, language_code: str | None = None
    ) -> Literal[True]: ...

    async def get_my_name(self, *, language_code: str | None = None) -> BotName: ...

    async def set_my_description(
        self, *, description: str | None = None, language_code: str | None = None
    ) -> Literal[True]: ...

    async def get_my_description(
        self, *, language_code: str | None = None
    ) -> BotDescription: ...

    async def set_my_short_description(
        self, *, short_description: str | None = None, language_code: str | None = None
    ) -> Literal[True]: ...

    async def get_my_short_description(
        self, *, language_code: str | None = None
    ) -> BotShortDescription: ...

    async def set_my_profile_photo(
        self, *, photo: InputProfilePhoto
    ) -> Literal[True]: ...

    async def remove_my_profile_photo(self) -> Literal[True]: ...

    async def set_chat_menu_button(
        self, *, chat_id: int | None = None, menu_button: MenuButton | None = None
    ) -> Literal[True]: ...

    async def get_chat_menu_button(
        self, *, chat_id: int | None = None
    ) -> MenuButton: ...

    async def set_my_default_administrator_rights(
        self,
        *,
        rights: ChatAdministratorRights | None = None,
        for_channels: bool | None = None,
    ) -> Literal[True]: ...

    async def get_my_default_administrator_rights(
        self, *, for_channels: bool | None = None
    ) -> ChatAdministratorRights: ...

    async def get_available_gifts(self) -> Gifts: ...

    async def send_gift(
        self,
        *,
        user_id: int | None = None,
        chat_id: int | str | None = None,
        gift_id: str,
        pay_for_upgrade: bool | None = None,
        text: str | None = None,
        text_parse_mode: ParseMode | None = None,
        text_entities: list[MessageEntity] | None = None,
    ) -> Literal[True]: ...

    async def gift_premium_subscription(
        self,
        *,
        user_id: int,
        month_count: int,
        star_count: int,
        text: str | None = None,
        text_parse_mode: ParseMode | None = None,
        text_entities: list[MessageEntity] | None = None,
    ) -> Literal[True]: ...

    async def verify_user(
        self,
        *,
        user_id: int,
        custom_description: str | None = None,
        custom_description_parse_mode: ParseMode | None = None,
        custom_description_entities: list[MessageEntity] | None = None,
    ) -> Literal[True]: ...

    async def verify_chat(
        self,
        *,
        chat_id: int | str,
        custom_description: str | None = None,
        custom_description_parse_mode: ParseMode | None = None,
        custom_description_entities: list[MessageEntity] | None = None,
    ) -> Literal[True]: ...

    async def remove_user_verification(self, *, user_id: int) -> Literal[True]: ...

    async def remove_chat_verification(
        self, *, chat_id: int | str
    ) -> Literal[True]: ...

    async def read_business_message(
        self, *, business_connection_id: str, chat_id: int, message_id: int
    ) -> Literal[True]: ...

    async def delete_business_messages(
        self, *, business_connection_id: str, message_ids: list[int]
    ) -> Literal[True]: ...

    async def set_business_account_name(
        self,
        *,
        business_connection_id: str,
        first_name: str,
        last_name: str | None = None,
    ) -> Literal[True]: ...

    async def set_business_account_username(
        self, *, business_connection_id: str, username: str | None = None
    ) -> Literal[True]: ...

    async def set_business_account_bio(
        self, *, business_connection_id: str, bio: str | None = None
    ) -> Literal[True]: ...

    async def set_business_account_profile_photo(
        self,
        *,
        business_connection_id: str,
        photo: InputProfilePhoto,
        is_public: bool | None = None,
    ) -> Literal[True]: ...

    async def remove_business_account_profile_photo(
        self, *, business_connection_id: str, is_public: bool | None = None
    ) -> Literal[True]: ...

    async def set_business_account_gift_settings(
        self,
        *,
        business_connection_id: str,
        show_gift_button: bool,
        accepted_gift_types: AcceptedGiftTypes,
    ) -> Literal[True]: ...

    async def get_business_account_star_balance(
        self, *, business_connection_id: str
    ) -> StarAmount: ...

    async def transfer_business_account_stars(
        self, *, business_connection_id: str, star_count: int
    ) -> Literal[True]: ...

    async def get_business_account_gifts(
        self,
        *,
        business_connection_id: str,
        exclude_unsaved: bool | None = None,
        exclude_saved: bool | None = None,
        exclude_unlimited: bool | None = None,
        exclude_limited_upgradable: bool | None = None,
        exclude_limited_non_upgradable: bool | None = None,
        exclude_unique: bool | None = None,
        exclude_from_blockchain: bool | None = None,
        sort_by_price: bool | None = None,
        offset: str | None = None,
        limit: int | None = None,
    ) -> OwnedGifts: ...

    async def get_user_gifts(
        self,
        *,
        user_id: int,
        exclude_unlimited: bool | None = None,
        exclude_limited_upgradable: bool | None = None,
        exclude_limited_non_upgradable: bool | None = None,
        exclude_from_blockchain: bool | None = None,
        exclude_unique: bool | None = None,
        sort_by_price: bool | None = None,
        offset: str | None = None,
        limit: int | None = None,
    ) -> OwnedGifts: ...

    async def get_chat_gifts(
        self,
        *,
        chat_id: int | str,
        exclude_unsaved: bool | None = None,
        exclude_saved: bool | None = None,
        exclude_unlimited: bool | None = None,
        exclude_limited_upgradable: bool | None = None,
        exclude_limited_non_upgradable: bool | None = None,
        exclude_from_blockchain: bool | None = None,
        exclude_unique: bool | None = None,
        sort_by_price: bool | None = None,
        offset: str | None = None,
        limit: int | None = None,
    ) -> OwnedGifts: ...

    async def get_unique_gift(self, *, name: str) -> UniqueGift: ...

    async def convert_gift_to_stars(
        self, *, business_connection_id: str, owned_gift_id: str
    ) -> Literal[True]: ...

    async def upgrade_gift(
        self,
        *,
        business_connection_id: str,
        owned_gift_id: str,
        keep_original_details: bool | None = None,
        star_count: int | None = None,
    ) -> Literal[True]: ...

    async def transfer_gift(
        self,
        *,
        business_connection_id: str,
        owned_gift_id: str,
        new_owner_chat_id: int,
        star_count: int | None = None,
    ) -> Literal[True]: ...

    async def delete_business_account_gift(
        self, *, business_connection_id: str, owned_gift_id: str
    ) -> Literal[True]: ...

    async def post_story(
        self,
        *,
        business_connection_id: str,
        content: InputStoryContent,
        active_period: int,
        caption: str | None = None,
        parse_mode: ParseMode | None = None,
        caption_entities: list[MessageEntity] | None = None,
        areas: list[StoryArea] | None = None,
        post_to_chat_page: bool | None = None,
        protect_content: bool | None = None,
    ) -> Story: ...

    async def repost_story(
        self,
        *,
        business_connection_id: str,
        from_chat_id: int,
        from_story_id: int,
        active_period: int,
        post_to_chat_page: bool | None = None,
        protect_content: bool | None = None,
    ) -> Story: ...

    async def edit_story(
        self,
        *,
        business_connection_id: str,
        story_id: int,
        content: InputStoryContent,
        caption: str | None = None,
        parse_mode: ParseMode | None = None,
        caption_entities: list[MessageEntity] | None = None,
        areas: list[StoryArea] | None = None,
    ) -> Story: ...

    async def delete_story(
        self, *, business_connection_id: str, story_id: int
    ) -> Literal[True]: ...

    async def answer_web_app_query(
        self, *, web_app_query_id: str, result: InlineQueryResult
    ) -> SentWebAppMessage: ...

    async def save_prepared_inline_message(
        self,
        *,
        user_id: int,
        result: InlineQueryResult,
        allow_user_chats: bool | None = None,
        allow_bot_chats: bool | None = None,
        allow_group_chats: bool | None = None,
        allow_channel_chats: bool | None = None,
    ) -> PreparedInlineMessage: ...

    async def save_prepared_keyboard_button(
        self, *, user_id: int, button: KeyboardButton
    ) -> PreparedKeyboardButton: ...

    async def edit_message_text(
        self,
        *,
        business_connection_id: str | None = None,
        chat_id: int | str | None = None,
        message_id: int | None = None,
        inline_message_id: str | None = None,
        text: str | None = None,
        parse_mode: ParseMode | None = None,
        entities: list[MessageEntity] | None = None,
        link_preview_options: LinkPreviewOptions | None = None,
        rich_message: InputRichMessage | None = None,
        reply_markup: InlineKeyboardMarkup | None = None,
    ) -> Message | Literal[True]: ...

    async def edit_message_caption(
        self,
        *,
        business_connection_id: str | None = None,
        chat_id: int | str | None = None,
        message_id: int | None = None,
        inline_message_id: str | None = None,
        caption: str | None = None,
        parse_mode: ParseMode | None = None,
        caption_entities: list[MessageEntity] | None = None,
        show_caption_above_media: bool | None = None,
        reply_markup: InlineKeyboardMarkup | None = None,
    ) -> Message | Literal[True]: ...

    async def edit_message_media(
        self,
        *,
        business_connection_id: str | None = None,
        chat_id: int | str | None = None,
        message_id: int | None = None,
        inline_message_id: str | None = None,
        media: InputMedia,
        reply_markup: InlineKeyboardMarkup | None = None,
    ) -> Message | Literal[True]: ...

    async def edit_message_live_location(
        self,
        *,
        business_connection_id: str | None = None,
        chat_id: int | str | None = None,
        message_id: int | None = None,
        inline_message_id: str | None = None,
        latitude: float,
        longitude: float,
        live_period: int | None = None,
        horizontal_accuracy: float | None = None,
        heading: int | None = None,
        proximity_alert_radius: int | None = None,
        reply_markup: InlineKeyboardMarkup | None = None,
    ) -> Message | Literal[True]: ...

    async def stop_message_live_location(
        self,
        *,
        business_connection_id: str | None = None,
        chat_id: int | str | None = None,
        message_id: int | None = None,
        inline_message_id: str | None = None,
        reply_markup: InlineKeyboardMarkup | None = None,
    ) -> Message | Literal[True]: ...

    async def edit_message_checklist(
        self,
        *,
        business_connection_id: str,
        chat_id: int | str,
        message_id: int,
        checklist: InputChecklist,
        reply_markup: InlineKeyboardMarkup | None = None,
    ) -> Message: ...

    async def edit_message_widget_data(
        self,
        *,
        chat_id: int | str | None = None,
        message_id: int | None = None,
        inline_message_id: str | None = None,
        public_data: str | None = None,
        chat_data: str | None = None,
    ) -> Literal[True]: ...

    async def edit_shared_widget_data(
        self, *, widget_id: str, public_data: str, cache_time: int | None = None
    ) -> Literal[True]: ...

    async def edit_message_reply_markup(
        self,
        *,
        business_connection_id: str | None = None,
        chat_id: int | str | None = None,
        message_id: int | None = None,
        inline_message_id: str | None = None,
        reply_markup: InlineKeyboardMarkup | None = None,
    ) -> Message | Literal[True]: ...

    async def stop_poll(
        self,
        *,
        business_connection_id: str | None = None,
        chat_id: int | str,
        message_id: int,
        reply_markup: InlineKeyboardMarkup | None = None,
    ) -> Poll: ...

    async def edit_ephemeral_message_text(
        self,
        *,
        chat_id: int | str,
        receiver_user_id: int,
        ephemeral_message_id: int,
        text: str | None = None,
        parse_mode: ParseMode | None = None,
        entities: list[MessageEntity] | None = None,
        rich_message: InputRichMessage | None = None,
        link_preview_options: LinkPreviewOptions | None = None,
        reply_markup: InlineKeyboardMarkup | None = None,
    ) -> Literal[True]: ...

    async def edit_ephemeral_message_media(
        self,
        *,
        chat_id: int | str,
        receiver_user_id: int,
        ephemeral_message_id: int,
        media: InputMedia,
        reply_markup: InlineKeyboardMarkup | None = None,
    ) -> Literal[True]: ...

    async def edit_ephemeral_message_caption(
        self,
        *,
        chat_id: int | str,
        receiver_user_id: int,
        ephemeral_message_id: int,
        caption: str | None = None,
        parse_mode: ParseMode | None = None,
        caption_entities: list[MessageEntity] | None = None,
        show_caption_above_media: bool | None = None,
        reply_markup: InlineKeyboardMarkup | None = None,
    ) -> Literal[True]: ...

    async def edit_ephemeral_message_reply_markup(
        self,
        *,
        chat_id: int | str,
        receiver_user_id: int,
        ephemeral_message_id: int,
        reply_markup: InlineKeyboardMarkup | None = None,
    ) -> Literal[True]: ...

    async def approve_suggested_post(
        self, *, chat_id: int, message_id: int, send_date: int | None = None
    ) -> Literal[True]: ...

    async def decline_suggested_post(
        self, *, chat_id: int, message_id: int, comment: str | None = None
    ) -> Literal[True]: ...

    async def delete_message(
        self, *, chat_id: int | str, message_id: int
    ) -> Literal[True]: ...

    async def delete_messages(
        self, *, chat_id: int | str, message_ids: list[int]
    ) -> Literal[True]: ...

    async def delete_ephemeral_message(
        self, *, chat_id: int | str, receiver_user_id: int, ephemeral_message_id: int
    ) -> Literal[True]: ...

    async def delete_message_reaction(
        self,
        *,
        chat_id: int | str,
        message_id: int,
        user_id: int | None = None,
        actor_chat_id: int | None = None,
    ) -> Literal[True]: ...

    async def delete_all_message_reactions(
        self,
        *,
        chat_id: int | str,
        user_id: int | None = None,
        actor_chat_id: int | None = None,
    ) -> Literal[True]: ...

    async def send_sticker(
        self,
        *,
        business_connection_id: str | None = None,
        chat_id: int | str | None = None,
        message_thread_id: int | None = None,
        direct_messages_topic_id: int | None = None,
        ephemeral_message_parameters: EphemeralMessageParameters | None = None,
        sticker: InputFile | str,
        emoji: str | None = None,
        disable_notification: bool | None = None,
        protect_content: bool | None = None,
        allow_paid_broadcast: bool | None = None,
        message_effect_id: str | None = None,
        suggested_post_parameters: SuggestedPostParameters | None = None,
        reply_parameters: ReplyParameters | None = None,
        reply_markup: InlineKeyboardMarkup
        | ReplyKeyboardMarkup
        | ReplyKeyboardRemove
        | ForceReply
        | None = None,
    ) -> Message: ...

    async def get_sticker_set(self, *, name: str) -> StickerSet: ...

    async def get_custom_emoji_stickers(
        self, *, custom_emoji_ids: list[str]
    ) -> list[Sticker]: ...

    async def upload_sticker_file(
        self,
        *,
        user_id: int,
        sticker: InputFile,
        sticker_format: Literal["static", "animated", "video"],
    ) -> File: ...

    async def create_new_sticker_set(
        self,
        *,
        user_id: int,
        name: str,
        title: str,
        stickers: list[InputSticker],
        sticker_type: Literal["regular", "mask", "custom_emoji"] | None = None,
        needs_repainting: bool | None = None,
    ) -> Literal[True]: ...

    async def add_sticker_to_set(
        self, *, user_id: int, name: str, sticker: InputSticker
    ) -> Literal[True]: ...

    async def set_sticker_position_in_set(
        self, *, sticker: str, position: int
    ) -> Literal[True]: ...

    async def delete_sticker_from_set(self, *, sticker: str) -> Literal[True]: ...

    async def replace_sticker_in_set(
        self, *, user_id: int, name: str, old_sticker: str, sticker: InputSticker
    ) -> Literal[True]: ...

    async def set_sticker_emoji_list(
        self, *, sticker: str, emoji_list: list[str]
    ) -> Literal[True]: ...

    async def set_sticker_keywords(
        self, *, sticker: str, keywords: list[str] | None = None
    ) -> Literal[True]: ...

    async def set_sticker_mask_position(
        self, *, sticker: str, mask_position: MaskPosition | None = None
    ) -> Literal[True]: ...

    async def set_sticker_set_title(
        self, *, name: str, title: str
    ) -> Literal[True]: ...

    async def set_sticker_set_thumbnail(
        self,
        *,
        name: str,
        user_id: int,
        thumbnail: InputFile | str | None = None,
        format: Literal["static", "animated", "video"],
    ) -> Literal[True]: ...

    async def set_custom_emoji_sticker_set_thumbnail(
        self, *, name: str, custom_emoji_id: str | None = None
    ) -> Literal[True]: ...

    async def delete_sticker_set(self, *, name: str) -> Literal[True]: ...

    async def send_rich_message(
        self,
        *,
        business_connection_id: str | None = None,
        chat_id: int | str | None = None,
        message_thread_id: int | None = None,
        direct_messages_topic_id: int | None = None,
        ephemeral_message_parameters: EphemeralMessageParameters | None = None,
        rich_message: InputRichMessage,
        disable_notification: bool | None = None,
        protect_content: bool | None = None,
        allow_paid_broadcast: bool | None = None,
        message_effect_id: str | None = None,
        suggested_post_parameters: SuggestedPostParameters | None = None,
        reply_parameters: ReplyParameters | None = None,
        reply_markup: InlineKeyboardMarkup
        | ReplyKeyboardMarkup
        | ReplyKeyboardRemove
        | ForceReply
        | None = None,
    ) -> Message: ...

    async def send_rich_message_draft(
        self,
        *,
        chat_id: int,
        message_thread_id: int | None = None,
        draft_id: int,
        rich_message: InputRichMessage,
        can_stop: bool | None = None,
        keep_on_stop: bool | None = None,
    ) -> Literal[True]: ...

    async def answer_inline_query(
        self,
        *,
        inline_query_id: str,
        results: list[InlineQueryResult],
        cache_time: int | None = None,
        is_personal: bool | None = None,
        next_offset: str | None = None,
        button: InlineQueryResultsButton | None = None,
    ) -> Literal[True]: ...

    async def send_invoice(
        self,
        *,
        chat_id: int | str,
        message_thread_id: int | None = None,
        direct_messages_topic_id: int | None = None,
        title: str,
        description: str,
        payload: str,
        provider_token: str | None = None,
        currency: str,
        prices: list[LabeledPrice],
        max_tip_amount: int | None = None,
        suggested_tip_amounts: list[int] | None = None,
        start_parameter: str | None = None,
        provider_data: str | None = None,
        photo_url: str | None = None,
        photo_size: int | None = None,
        photo_width: int | None = None,
        photo_height: int | None = None,
        need_name: bool | None = None,
        need_phone_number: bool | None = None,
        need_email: bool | None = None,
        need_shipping_address: bool | None = None,
        send_phone_number_to_provider: bool | None = None,
        send_email_to_provider: bool | None = None,
        is_flexible: bool | None = None,
        disable_notification: bool | None = None,
        protect_content: bool | None = None,
        allow_paid_broadcast: bool | None = None,
        message_effect_id: str | None = None,
        suggested_post_parameters: SuggestedPostParameters | None = None,
        reply_parameters: ReplyParameters | None = None,
        reply_markup: InlineKeyboardMarkup | None = None,
    ) -> Message: ...

    async def create_invoice_link(
        self,
        *,
        business_connection_id: str | None = None,
        title: str,
        description: str,
        payload: str,
        provider_token: str | None = None,
        currency: str,
        prices: list[LabeledPrice],
        subscription_period: int | None = None,
        max_tip_amount: int | None = None,
        suggested_tip_amounts: list[int] | None = None,
        provider_data: str | None = None,
        photo_url: str | None = None,
        photo_size: int | None = None,
        photo_width: int | None = None,
        photo_height: int | None = None,
        need_name: bool | None = None,
        need_phone_number: bool | None = None,
        need_email: bool | None = None,
        need_shipping_address: bool | None = None,
        send_phone_number_to_provider: bool | None = None,
        send_email_to_provider: bool | None = None,
        is_flexible: bool | None = None,
    ) -> str: ...

    async def answer_shipping_query(
        self,
        *,
        shipping_query_id: str,
        ok: bool,
        shipping_options: list[ShippingOption] | None = None,
        error_message: str | None = None,
    ) -> Literal[True]: ...

    async def answer_pre_checkout_query(
        self, *, pre_checkout_query_id: str, ok: bool, error_message: str | None = None
    ) -> Literal[True]: ...

    async def get_my_star_balance(self) -> StarAmount: ...

    async def get_star_transactions(
        self, *, offset: int | None = None, limit: int | None = None
    ) -> StarTransactions: ...

    async def refund_star_payment(
        self, *, user_id: int, telegram_payment_charge_id: str
    ) -> Literal[True]: ...

    async def edit_user_star_subscription(
        self, *, user_id: int, telegram_payment_charge_id: str, is_canceled: bool
    ) -> Literal[True]: ...

    async def set_passport_data_errors(
        self, *, user_id: int, errors: list[PassportElementError]
    ) -> Literal[True]: ...

    async def send_game(
        self,
        *,
        business_connection_id: str | None = None,
        chat_id: int | str,
        message_thread_id: int | None = None,
        game_short_name: str,
        disable_notification: bool | None = None,
        protect_content: bool | None = None,
        allow_paid_broadcast: bool | None = None,
        message_effect_id: str | None = None,
        reply_parameters: ReplyParameters | None = None,
        reply_markup: InlineKeyboardMarkup | None = None,
    ) -> Message: ...

    async def set_game_score(
        self,
        *,
        user_id: int,
        score: int,
        force: bool | None = None,
        disable_edit_message: bool | None = None,
        chat_id: int | None = None,
        message_id: int | None = None,
        inline_message_id: str | None = None,
    ) -> Message | Literal[True]: ...

    async def get_game_high_scores(
        self,
        *,
        user_id: int,
        chat_id: int | None = None,
        message_id: int | None = None,
        inline_message_id: str | None = None,
    ) -> list[GameHighScore]: ...
