# Telegram Bot API 10.5，由 scripts/generate.py 生成。
from typing import TYPE_CHECKING, Literal

from .model import (
    File,
    Poll,
    Gifts,
    Story,
    Update,
    BotName,
    Message,
    Sticker,
    DiceEmoji,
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
    ChatActionType,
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

if TYPE_CHECKING:
    from typing_extensions import TypeForm

    RESULT_TYPES: dict[str, TypeForm[object]]

RESULT_TYPES = {
    "get_updates": list[Update],
    "set_webhook": Literal[True],
    "delete_webhook": Literal[True],
    "get_webhook_info": WebhookInfo,
    "get_me": BotFullInfo,
    "log_out": Literal[True],
    "close": Literal[True],
    "send_message": Message,
    "forward_message": Message,
    "forward_messages": list[MessageId],
    "copy_message": MessageId,
    "copy_messages": list[MessageId],
    "send_photo": Message,
    "send_live_photo": Message,
    "send_audio": Message,
    "send_document": Message,
    "send_video": Message,
    "send_animation": Message,
    "send_voice": Message,
    "send_video_note": Message,
    "send_widget": Message,
    "send_shared_widget": Message,
    "send_paid_media": Message,
    "send_media_group": list[Message],
    "send_location": Message,
    "send_venue": Message,
    "send_contact": Message,
    "send_poll": Message,
    "send_checklist": Message,
    "send_dice": Message,
    "send_message_draft": Literal[True],
    "send_chat_action": Literal[True],
    "set_message_reaction": Literal[True],
    "get_user_profile_photos": UserProfilePhotos,
    "get_user_profile_audios": UserProfileAudios,
    "set_user_emoji_status": Literal[True],
    "get_file": File,
    "ban_chat_member": Literal[True],
    "unban_chat_member": Literal[True],
    "restrict_chat_member": Literal[True],
    "promote_chat_member": Literal[True],
    "set_chat_administrator_custom_title": Literal[True],
    "set_chat_member_tag": Literal[True],
    "ban_chat_sender_chat": Literal[True],
    "unban_chat_sender_chat": Literal[True],
    "set_chat_permissions": Literal[True],
    "export_chat_invite_link": str,
    "create_chat_invite_link": ChatInviteLink,
    "edit_chat_invite_link": ChatInviteLink,
    "create_chat_subscription_invite_link": ChatInviteLink,
    "edit_chat_subscription_invite_link": ChatInviteLink,
    "revoke_chat_invite_link": ChatInviteLink,
    "approve_chat_join_request": Literal[True],
    "decline_chat_join_request": Literal[True],
    "answer_chat_join_request_query": Literal[True],
    "send_chat_join_request_web_app": Literal[True],
    "set_chat_photo": Literal[True],
    "delete_chat_photo": Literal[True],
    "set_chat_title": Literal[True],
    "set_chat_description": Literal[True],
    "pin_chat_message": Literal[True],
    "unpin_chat_message": Literal[True],
    "unpin_all_chat_messages": Literal[True],
    "leave_chat": Literal[True],
    "get_chat": ChatFullInfo,
    "get_chat_administrators": list[ChatMember],
    "get_chat_member_count": int,
    "get_chat_member": ChatMember,
    "get_chat_share_theme_backdrops": ChatShareThemeBackdrops,
    "get_user_personal_chat_messages": list[Message],
    "set_chat_sticker_set": Literal[True],
    "delete_chat_sticker_set": Literal[True],
    "get_forum_topic_icon_stickers": list[Sticker],
    "create_forum_topic": ForumTopic,
    "edit_forum_topic": Literal[True],
    "close_forum_topic": Literal[True],
    "reopen_forum_topic": Literal[True],
    "delete_forum_topic": Literal[True],
    "unpin_all_forum_topic_messages": Literal[True],
    "edit_general_forum_topic": Literal[True],
    "close_general_forum_topic": Literal[True],
    "reopen_general_forum_topic": Literal[True],
    "hide_general_forum_topic": Literal[True],
    "unhide_general_forum_topic": Literal[True],
    "unpin_all_general_forum_topic_messages": Literal[True],
    "answer_callback_query": Literal[True],
    "answer_widget_query": Literal[True],
    "answer_guest_query": SentGuestMessage,
    "get_user_chat_boosts": UserChatBoosts,
    "get_business_connection": BusinessConnection,
    "get_managed_bot_token": str,
    "replace_managed_bot_token": str,
    "get_managed_bot_access_settings": BotAccessSettings,
    "set_managed_bot_access_settings": Literal[True],
    "set_my_settings": Literal[True],
    "set_my_commands": Literal[True],
    "delete_my_commands": Literal[True],
    "get_my_commands": list[BotCommand],
    "set_my_name": Literal[True],
    "get_my_name": BotName,
    "set_my_description": Literal[True],
    "get_my_description": BotDescription,
    "set_my_short_description": Literal[True],
    "get_my_short_description": BotShortDescription,
    "set_my_profile_photo": Literal[True],
    "remove_my_profile_photo": Literal[True],
    "set_chat_menu_button": Literal[True],
    "get_chat_menu_button": MenuButton,
    "set_my_default_administrator_rights": Literal[True],
    "get_my_default_administrator_rights": ChatAdministratorRights,
    "get_available_gifts": Gifts,
    "send_gift": Literal[True],
    "gift_premium_subscription": Literal[True],
    "verify_user": Literal[True],
    "verify_chat": Literal[True],
    "remove_user_verification": Literal[True],
    "remove_chat_verification": Literal[True],
    "read_business_message": Literal[True],
    "delete_business_messages": Literal[True],
    "set_business_account_name": Literal[True],
    "set_business_account_username": Literal[True],
    "set_business_account_bio": Literal[True],
    "set_business_account_profile_photo": Literal[True],
    "remove_business_account_profile_photo": Literal[True],
    "set_business_account_gift_settings": Literal[True],
    "get_business_account_star_balance": StarAmount,
    "transfer_business_account_stars": Literal[True],
    "get_business_account_gifts": OwnedGifts,
    "get_user_gifts": OwnedGifts,
    "get_chat_gifts": OwnedGifts,
    "get_unique_gift": UniqueGift,
    "convert_gift_to_stars": Literal[True],
    "upgrade_gift": Literal[True],
    "transfer_gift": Literal[True],
    "delete_business_account_gift": Literal[True],
    "post_story": Story,
    "repost_story": Story,
    "edit_story": Story,
    "delete_story": Literal[True],
    "answer_web_app_query": SentWebAppMessage,
    "save_prepared_inline_message": PreparedInlineMessage,
    "save_prepared_keyboard_button": PreparedKeyboardButton,
    "edit_message_text": Message | Literal[True],
    "edit_message_caption": Message | Literal[True],
    "edit_message_media": Message | Literal[True],
    "edit_message_live_location": Message | Literal[True],
    "stop_message_live_location": Message | Literal[True],
    "edit_message_checklist": Message,
    "edit_message_widget_data": Literal[True],
    "edit_shared_widget_data": Literal[True],
    "edit_message_reply_markup": Message | Literal[True],
    "stop_poll": Poll,
    "edit_ephemeral_message_text": Literal[True],
    "edit_ephemeral_message_media": Literal[True],
    "edit_ephemeral_message_caption": Literal[True],
    "edit_ephemeral_message_reply_markup": Literal[True],
    "approve_suggested_post": Literal[True],
    "decline_suggested_post": Literal[True],
    "delete_message": Literal[True],
    "delete_messages": Literal[True],
    "delete_ephemeral_message": Literal[True],
    "delete_message_reaction": Literal[True],
    "delete_all_message_reactions": Literal[True],
    "send_sticker": Message,
    "get_sticker_set": StickerSet,
    "get_custom_emoji_stickers": list[Sticker],
    "upload_sticker_file": File,
    "create_new_sticker_set": Literal[True],
    "add_sticker_to_set": Literal[True],
    "set_sticker_position_in_set": Literal[True],
    "delete_sticker_from_set": Literal[True],
    "replace_sticker_in_set": Literal[True],
    "set_sticker_emoji_list": Literal[True],
    "set_sticker_keywords": Literal[True],
    "set_sticker_mask_position": Literal[True],
    "set_sticker_set_title": Literal[True],
    "set_sticker_set_thumbnail": Literal[True],
    "set_custom_emoji_sticker_set_thumbnail": Literal[True],
    "delete_sticker_set": Literal[True],
    "send_rich_message": Message,
    "send_rich_message_draft": Literal[True],
    "answer_inline_query": Literal[True],
    "send_invoice": Message,
    "create_invoice_link": str,
    "answer_shipping_query": Literal[True],
    "answer_pre_checkout_query": Literal[True],
    "get_my_star_balance": StarAmount,
    "get_star_transactions": StarTransactions,
    "refund_star_payment": Literal[True],
    "edit_user_star_subscription": Literal[True],
    "set_passport_data_errors": Literal[True],
    "send_game": Message,
    "set_game_score": Message | Literal[True],
    "get_game_high_scores": list[GameHighScore],
}


class API:
    if TYPE_CHECKING:

        async def get_updates(
            self,
            *,
            offset: int | None = None,
            limit: int | None = None,
            timeout: int | None = None,  # noqa: ASYNC109 - Telegram long polling parameter
            allowed_updates: list[str] | None = None,
        ) -> list[Update]:
            """https://core.telegram.org/bots/api#getupdates"""
            ...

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
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#setwebhook"""
            ...

        async def delete_webhook(
            self,
            *,
            drop_pending_updates: bool | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#deletewebhook"""
            ...

        async def get_webhook_info(self) -> WebhookInfo:
            """https://core.telegram.org/bots/api#getwebhookinfo"""
            ...

        async def get_me(self) -> BotFullInfo:
            """https://core.telegram.org/bots/api#getme"""
            ...

        async def log_out(self) -> Literal[True]:
            """https://core.telegram.org/bots/api#logout"""
            ...

        async def close(self) -> Literal[True]:
            """https://core.telegram.org/bots/api#close"""
            ...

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
        ) -> Message:
            """https://core.telegram.org/bots/api#sendmessage"""
            ...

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
        ) -> Message:
            """https://core.telegram.org/bots/api#forwardmessage"""
            ...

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
        ) -> list[MessageId]:
            """https://core.telegram.org/bots/api#forwardmessages"""
            ...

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
        ) -> MessageId:
            """https://core.telegram.org/bots/api#copymessage"""
            ...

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
        ) -> list[MessageId]:
            """https://core.telegram.org/bots/api#copymessages"""
            ...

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
        ) -> Message:
            """https://core.telegram.org/bots/api#sendphoto"""
            ...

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
        ) -> Message:
            """https://core.telegram.org/bots/api#sendlivephoto"""
            ...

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
        ) -> Message:
            """https://core.telegram.org/bots/api#sendaudio"""
            ...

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
        ) -> Message:
            """https://core.telegram.org/bots/api#senddocument"""
            ...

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
        ) -> Message:
            """https://core.telegram.org/bots/api#sendvideo"""
            ...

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
        ) -> Message:
            """https://core.telegram.org/bots/api#sendanimation"""
            ...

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
        ) -> Message:
            """https://core.telegram.org/bots/api#sendvoice"""
            ...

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
        ) -> Message:
            """https://core.telegram.org/bots/api#sendvideonote"""
            ...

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
        ) -> Message:
            """https://core.telegram.org/bots/api#sendwidget"""
            ...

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
        ) -> Message:
            """https://core.telegram.org/bots/api#sendsharedwidget"""
            ...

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
        ) -> Message:
            """https://core.telegram.org/bots/api#sendpaidmedia"""
            ...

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
        ) -> list[Message]:
            """https://core.telegram.org/bots/api#sendmediagroup"""
            ...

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
        ) -> Message:
            """https://core.telegram.org/bots/api#sendlocation"""
            ...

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
        ) -> Message:
            """https://core.telegram.org/bots/api#sendvenue"""
            ...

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
        ) -> Message:
            """https://core.telegram.org/bots/api#sendcontact"""
            ...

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
        ) -> Message:
            """https://core.telegram.org/bots/api#sendpoll"""
            ...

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
        ) -> Message:
            """https://core.telegram.org/bots/api#sendchecklist"""
            ...

        async def send_dice(
            self,
            *,
            business_connection_id: str | None = None,
            chat_id: int | str,
            message_thread_id: int | None = None,
            direct_messages_topic_id: int | None = None,
            emoji: DiceEmoji | None = None,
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
        ) -> Message:
            """https://core.telegram.org/bots/api#senddice"""
            ...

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
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#sendmessagedraft"""
            ...

        async def send_chat_action(
            self,
            *,
            business_connection_id: str | None = None,
            chat_id: int | str,
            message_thread_id: int | None = None,
            action: ChatActionType,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#sendchataction"""
            ...

        async def set_message_reaction(
            self,
            *,
            chat_id: int | str,
            message_id: int,
            reaction: list[ReactionType] | None = None,
            is_big: bool | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#setmessagereaction"""
            ...

        async def get_user_profile_photos(
            self,
            *,
            user_id: int,
            offset: int | None = None,
            limit: int | None = None,
        ) -> UserProfilePhotos:
            """https://core.telegram.org/bots/api#getuserprofilephotos"""
            ...

        async def get_user_profile_audios(
            self,
            *,
            user_id: int,
            offset: int | None = None,
            limit: int | None = None,
        ) -> UserProfileAudios:
            """https://core.telegram.org/bots/api#getuserprofileaudios"""
            ...

        async def set_user_emoji_status(
            self,
            *,
            user_id: int,
            emoji_status_custom_emoji_id: str | None = None,
            emoji_status_expiration_date: int | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#setuseremojistatus"""
            ...

        async def get_file(
            self,
            *,
            file_id: str,
        ) -> File:
            """https://core.telegram.org/bots/api#getfile"""
            ...

        async def ban_chat_member(
            self,
            *,
            chat_id: int | str,
            user_id: int,
            until_date: int | None = None,
            revoke_messages: bool | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#banchatmember"""
            ...

        async def unban_chat_member(
            self,
            *,
            chat_id: int | str,
            user_id: int,
            only_if_banned: bool | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#unbanchatmember"""
            ...

        async def restrict_chat_member(
            self,
            *,
            chat_id: int | str,
            user_id: int,
            permissions: ChatPermissions,
            use_independent_chat_permissions: bool | None = None,
            until_date: int | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#restrictchatmember"""
            ...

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
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#promotechatmember"""
            ...

        async def set_chat_administrator_custom_title(
            self,
            *,
            chat_id: int | str,
            user_id: int,
            custom_title: str,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#setchatadministratorcustomtitle"""
            ...

        async def set_chat_member_tag(
            self,
            *,
            chat_id: int | str,
            user_id: int,
            tag: str | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#setchatmembertag"""
            ...

        async def ban_chat_sender_chat(
            self,
            *,
            chat_id: int | str,
            sender_chat_id: int,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#banchatsenderchat"""
            ...

        async def unban_chat_sender_chat(
            self,
            *,
            chat_id: int | str,
            sender_chat_id: int,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#unbanchatsenderchat"""
            ...

        async def set_chat_permissions(
            self,
            *,
            chat_id: int | str,
            permissions: ChatPermissions,
            use_independent_chat_permissions: bool | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#setchatpermissions"""
            ...

        async def export_chat_invite_link(
            self,
            *,
            chat_id: int | str,
        ) -> str:
            """https://core.telegram.org/bots/api#exportchatinvitelink"""
            ...

        async def create_chat_invite_link(
            self,
            *,
            chat_id: int | str,
            name: str | None = None,
            expire_date: int | None = None,
            member_limit: int | None = None,
            creates_join_request: bool | None = None,
        ) -> ChatInviteLink:
            """https://core.telegram.org/bots/api#createchatinvitelink"""
            ...

        async def edit_chat_invite_link(
            self,
            *,
            chat_id: int | str,
            invite_link: str,
            name: str | None = None,
            expire_date: int | None = None,
            member_limit: int | None = None,
            creates_join_request: bool | None = None,
        ) -> ChatInviteLink:
            """https://core.telegram.org/bots/api#editchatinvitelink"""
            ...

        async def create_chat_subscription_invite_link(
            self,
            *,
            chat_id: int | str,
            name: str | None = None,
            subscription_period: int,
            subscription_price: int,
        ) -> ChatInviteLink:
            """https://core.telegram.org/bots/api#createchatsubscriptioninvitelink"""
            ...

        async def edit_chat_subscription_invite_link(
            self,
            *,
            chat_id: int | str,
            invite_link: str,
            name: str | None = None,
        ) -> ChatInviteLink:
            """https://core.telegram.org/bots/api#editchatsubscriptioninvitelink"""
            ...

        async def revoke_chat_invite_link(
            self,
            *,
            chat_id: int | str,
            invite_link: str,
        ) -> ChatInviteLink:
            """https://core.telegram.org/bots/api#revokechatinvitelink"""
            ...

        async def approve_chat_join_request(
            self,
            *,
            chat_id: int | str,
            user_id: int,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#approvechatjoinrequest"""
            ...

        async def decline_chat_join_request(
            self,
            *,
            chat_id: int | str,
            user_id: int,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#declinechatjoinrequest"""
            ...

        async def answer_chat_join_request_query(
            self,
            *,
            chat_join_request_query_id: str,
            result: Literal["approve", "decline", "queue"],
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#answerchatjoinrequestquery"""
            ...

        async def send_chat_join_request_web_app(
            self,
            *,
            chat_join_request_query_id: str,
            web_app_url: str,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#sendchatjoinrequestwebapp"""
            ...

        async def set_chat_photo(
            self,
            *,
            chat_id: int | str,
            photo: InputFile,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#setchatphoto"""
            ...

        async def delete_chat_photo(
            self,
            *,
            chat_id: int | str,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#deletechatphoto"""
            ...

        async def set_chat_title(
            self,
            *,
            chat_id: int | str,
            title: str,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#setchattitle"""
            ...

        async def set_chat_description(
            self,
            *,
            chat_id: int | str,
            description: str | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#setchatdescription"""
            ...

        async def pin_chat_message(
            self,
            *,
            business_connection_id: str | None = None,
            chat_id: int | str,
            message_id: int,
            disable_notification: bool | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#pinchatmessage"""
            ...

        async def unpin_chat_message(
            self,
            *,
            business_connection_id: str | None = None,
            chat_id: int | str,
            message_id: int | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#unpinchatmessage"""
            ...

        async def unpin_all_chat_messages(
            self,
            *,
            chat_id: int | str,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#unpinallchatmessages"""
            ...

        async def leave_chat(
            self,
            *,
            chat_id: int | str,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#leavechat"""
            ...

        async def get_chat(
            self,
            *,
            chat_id: int | str,
        ) -> ChatFullInfo:
            """https://core.telegram.org/bots/api#getchat"""
            ...

        async def get_chat_administrators(
            self,
            *,
            chat_id: int | str,
            return_bots: bool | None = None,
        ) -> list[ChatMember]:
            """https://core.telegram.org/bots/api#getchatadministrators"""
            ...

        async def get_chat_member_count(
            self,
            *,
            chat_id: int | str,
        ) -> int:
            """https://core.telegram.org/bots/api#getchatmembercount"""
            ...

        async def get_chat_member(
            self,
            *,
            chat_id: int | str,
            user_id: int,
        ) -> ChatMember:
            """https://core.telegram.org/bots/api#getchatmember"""
            ...

        async def get_chat_share_theme_backdrops(self) -> ChatShareThemeBackdrops:
            """https://core.telegram.org/bots/api#getchatsharethemebackdrops"""
            ...

        async def get_user_personal_chat_messages(
            self,
            *,
            user_id: int,
            limit: int,
        ) -> list[Message]:
            """https://core.telegram.org/bots/api#getuserpersonalchatmessages"""
            ...

        async def set_chat_sticker_set(
            self,
            *,
            chat_id: int | str,
            sticker_set_name: str,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#setchatstickerset"""
            ...

        async def delete_chat_sticker_set(
            self,
            *,
            chat_id: int | str,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#deletechatstickerset"""
            ...

        async def get_forum_topic_icon_stickers(self) -> list[Sticker]:
            """https://core.telegram.org/bots/api#getforumtopiciconstickers"""
            ...

        async def create_forum_topic(
            self,
            *,
            chat_id: int | str,
            name: str,
            icon_color: int | None = None,
            icon_custom_emoji_id: str | None = None,
        ) -> ForumTopic:
            """https://core.telegram.org/bots/api#createforumtopic"""
            ...

        async def edit_forum_topic(
            self,
            *,
            chat_id: int | str,
            message_thread_id: int,
            name: str | None = None,
            icon_custom_emoji_id: str | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#editforumtopic"""
            ...

        async def close_forum_topic(
            self,
            *,
            chat_id: int | str,
            message_thread_id: int,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#closeforumtopic"""
            ...

        async def reopen_forum_topic(
            self,
            *,
            chat_id: int | str,
            message_thread_id: int,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#reopenforumtopic"""
            ...

        async def delete_forum_topic(
            self,
            *,
            chat_id: int | str,
            message_thread_id: int,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#deleteforumtopic"""
            ...

        async def unpin_all_forum_topic_messages(
            self,
            *,
            chat_id: int | str,
            message_thread_id: int,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#unpinallforumtopicmessages"""
            ...

        async def edit_general_forum_topic(
            self,
            *,
            chat_id: int | str,
            name: str,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#editgeneralforumtopic"""
            ...

        async def close_general_forum_topic(
            self,
            *,
            chat_id: int | str,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#closegeneralforumtopic"""
            ...

        async def reopen_general_forum_topic(
            self,
            *,
            chat_id: int | str,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#reopengeneralforumtopic"""
            ...

        async def hide_general_forum_topic(
            self,
            *,
            chat_id: int | str,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#hidegeneralforumtopic"""
            ...

        async def unhide_general_forum_topic(
            self,
            *,
            chat_id: int | str,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#unhidegeneralforumtopic"""
            ...

        async def unpin_all_general_forum_topic_messages(
            self,
            *,
            chat_id: int | str,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#unpinallgeneralforumtopicmessages"""
            ...

        async def answer_callback_query(
            self,
            *,
            callback_query_id: str,
            text: str | None = None,
            show_alert: bool | None = None,
            url: str | None = None,
            cache_time: int | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#answercallbackquery"""
            ...

        async def answer_widget_query(
            self,
            *,
            widget_query_id: str,
            data: str | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#answerwidgetquery"""
            ...

        async def answer_guest_query(
            self,
            *,
            guest_query_id: str,
            result: InlineQueryResult,
        ) -> SentGuestMessage:
            """https://core.telegram.org/bots/api#answerguestquery"""
            ...

        async def get_user_chat_boosts(
            self,
            *,
            chat_id: int | str,
            user_id: int,
        ) -> UserChatBoosts:
            """https://core.telegram.org/bots/api#getuserchatboosts"""
            ...

        async def get_business_connection(
            self,
            *,
            business_connection_id: str,
        ) -> BusinessConnection:
            """https://core.telegram.org/bots/api#getbusinessconnection"""
            ...

        async def get_managed_bot_token(
            self,
            *,
            user_id: int,
        ) -> str:
            """https://core.telegram.org/bots/api#getmanagedbottoken"""
            ...

        async def replace_managed_bot_token(
            self,
            *,
            user_id: int,
        ) -> str:
            """https://core.telegram.org/bots/api#replacemanagedbottoken"""
            ...

        async def get_managed_bot_access_settings(
            self,
            *,
            user_id: int,
        ) -> BotAccessSettings:
            """https://core.telegram.org/bots/api#getmanagedbotaccesssettings"""
            ...

        async def set_managed_bot_access_settings(
            self,
            *,
            user_id: int,
            is_access_restricted: bool,
            added_user_ids: list[int] | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#setmanagedbotaccesssettings"""
            ...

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
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#setmysettings"""
            ...

        async def set_my_commands(
            self,
            *,
            commands: list[BotCommand],
            scope: BotCommandScope | None = None,
            language_code: str | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#setmycommands"""
            ...

        async def delete_my_commands(
            self,
            *,
            scope: BotCommandScope | None = None,
            language_code: str | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#deletemycommands"""
            ...

        async def get_my_commands(
            self,
            *,
            scope: BotCommandScope | None = None,
            language_code: str | None = None,
        ) -> list[BotCommand]:
            """https://core.telegram.org/bots/api#getmycommands"""
            ...

        async def set_my_name(
            self,
            *,
            name: str | None = None,
            language_code: str | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#setmyname"""
            ...

        async def get_my_name(
            self,
            *,
            language_code: str | None = None,
        ) -> BotName:
            """https://core.telegram.org/bots/api#getmyname"""
            ...

        async def set_my_description(
            self,
            *,
            description: str | None = None,
            language_code: str | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#setmydescription"""
            ...

        async def get_my_description(
            self,
            *,
            language_code: str | None = None,
        ) -> BotDescription:
            """https://core.telegram.org/bots/api#getmydescription"""
            ...

        async def set_my_short_description(
            self,
            *,
            short_description: str | None = None,
            language_code: str | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#setmyshortdescription"""
            ...

        async def get_my_short_description(
            self,
            *,
            language_code: str | None = None,
        ) -> BotShortDescription:
            """https://core.telegram.org/bots/api#getmyshortdescription"""
            ...

        async def set_my_profile_photo(
            self,
            *,
            photo: InputProfilePhoto,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#setmyprofilephoto"""
            ...

        async def remove_my_profile_photo(self) -> Literal[True]:
            """https://core.telegram.org/bots/api#removemyprofilephoto"""
            ...

        async def set_chat_menu_button(
            self,
            *,
            chat_id: int | None = None,
            menu_button: MenuButton | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#setchatmenubutton"""
            ...

        async def get_chat_menu_button(
            self,
            *,
            chat_id: int | None = None,
        ) -> MenuButton:
            """https://core.telegram.org/bots/api#getchatmenubutton"""
            ...

        async def set_my_default_administrator_rights(
            self,
            *,
            rights: ChatAdministratorRights | None = None,
            for_channels: bool | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#setmydefaultadministratorrights"""
            ...

        async def get_my_default_administrator_rights(
            self,
            *,
            for_channels: bool | None = None,
        ) -> ChatAdministratorRights:
            """https://core.telegram.org/bots/api#getmydefaultadministratorrights"""
            ...

        async def get_available_gifts(self) -> Gifts:
            """https://core.telegram.org/bots/api#getavailablegifts"""
            ...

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
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#sendgift"""
            ...

        async def gift_premium_subscription(
            self,
            *,
            user_id: int,
            month_count: int,
            star_count: int,
            text: str | None = None,
            text_parse_mode: ParseMode | None = None,
            text_entities: list[MessageEntity] | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#giftpremiumsubscription"""
            ...

        async def verify_user(
            self,
            *,
            user_id: int,
            custom_description: str | None = None,
            custom_description_parse_mode: ParseMode | None = None,
            custom_description_entities: list[MessageEntity] | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#verifyuser"""
            ...

        async def verify_chat(
            self,
            *,
            chat_id: int | str,
            custom_description: str | None = None,
            custom_description_parse_mode: ParseMode | None = None,
            custom_description_entities: list[MessageEntity] | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#verifychat"""
            ...

        async def remove_user_verification(
            self,
            *,
            user_id: int,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#removeuserverification"""
            ...

        async def remove_chat_verification(
            self,
            *,
            chat_id: int | str,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#removechatverification"""
            ...

        async def read_business_message(
            self,
            *,
            business_connection_id: str,
            chat_id: int,
            message_id: int,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#readbusinessmessage"""
            ...

        async def delete_business_messages(
            self,
            *,
            business_connection_id: str,
            message_ids: list[int],
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#deletebusinessmessages"""
            ...

        async def set_business_account_name(
            self,
            *,
            business_connection_id: str,
            first_name: str,
            last_name: str | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#setbusinessaccountname"""
            ...

        async def set_business_account_username(
            self,
            *,
            business_connection_id: str,
            username: str | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#setbusinessaccountusername"""
            ...

        async def set_business_account_bio(
            self,
            *,
            business_connection_id: str,
            bio: str | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#setbusinessaccountbio"""
            ...

        async def set_business_account_profile_photo(
            self,
            *,
            business_connection_id: str,
            photo: InputProfilePhoto,
            is_public: bool | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#setbusinessaccountprofilephoto"""
            ...

        async def remove_business_account_profile_photo(
            self,
            *,
            business_connection_id: str,
            is_public: bool | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#removebusinessaccountprofilephoto"""
            ...

        async def set_business_account_gift_settings(
            self,
            *,
            business_connection_id: str,
            show_gift_button: bool,
            accepted_gift_types: AcceptedGiftTypes,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#setbusinessaccountgiftsettings"""
            ...

        async def get_business_account_star_balance(
            self,
            *,
            business_connection_id: str,
        ) -> StarAmount:
            """https://core.telegram.org/bots/api#getbusinessaccountstarbalance"""
            ...

        async def transfer_business_account_stars(
            self,
            *,
            business_connection_id: str,
            star_count: int,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#transferbusinessaccountstars"""
            ...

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
        ) -> OwnedGifts:
            """https://core.telegram.org/bots/api#getbusinessaccountgifts"""
            ...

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
        ) -> OwnedGifts:
            """https://core.telegram.org/bots/api#getusergifts"""
            ...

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
        ) -> OwnedGifts:
            """https://core.telegram.org/bots/api#getchatgifts"""
            ...

        async def get_unique_gift(
            self,
            *,
            name: str,
        ) -> UniqueGift:
            """https://core.telegram.org/bots/api#getuniquegift"""
            ...

        async def convert_gift_to_stars(
            self,
            *,
            business_connection_id: str,
            owned_gift_id: str,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#convertgifttostars"""
            ...

        async def upgrade_gift(
            self,
            *,
            business_connection_id: str,
            owned_gift_id: str,
            keep_original_details: bool | None = None,
            star_count: int | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#upgradegift"""
            ...

        async def transfer_gift(
            self,
            *,
            business_connection_id: str,
            owned_gift_id: str,
            new_owner_chat_id: int,
            star_count: int | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#transfergift"""
            ...

        async def delete_business_account_gift(
            self,
            *,
            business_connection_id: str,
            owned_gift_id: str,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#deletebusinessaccountgift"""
            ...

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
        ) -> Story:
            """https://core.telegram.org/bots/api#poststory"""
            ...

        async def repost_story(
            self,
            *,
            business_connection_id: str,
            from_chat_id: int,
            from_story_id: int,
            active_period: int,
            post_to_chat_page: bool | None = None,
            protect_content: bool | None = None,
        ) -> Story:
            """https://core.telegram.org/bots/api#repoststory"""
            ...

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
        ) -> Story:
            """https://core.telegram.org/bots/api#editstory"""
            ...

        async def delete_story(
            self,
            *,
            business_connection_id: str,
            story_id: int,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#deletestory"""
            ...

        async def answer_web_app_query(
            self,
            *,
            web_app_query_id: str,
            result: InlineQueryResult,
        ) -> SentWebAppMessage:
            """https://core.telegram.org/bots/api#answerwebappquery"""
            ...

        async def save_prepared_inline_message(
            self,
            *,
            user_id: int,
            result: InlineQueryResult,
            allow_user_chats: bool | None = None,
            allow_bot_chats: bool | None = None,
            allow_group_chats: bool | None = None,
            allow_channel_chats: bool | None = None,
        ) -> PreparedInlineMessage:
            """https://core.telegram.org/bots/api#savepreparedinlinemessage"""
            ...

        async def save_prepared_keyboard_button(
            self,
            *,
            user_id: int,
            button: KeyboardButton,
        ) -> PreparedKeyboardButton:
            """https://core.telegram.org/bots/api#savepreparedkeyboardbutton"""
            ...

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
        ) -> Message | Literal[True]:
            """https://core.telegram.org/bots/api#editmessagetext"""
            ...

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
        ) -> Message | Literal[True]:
            """https://core.telegram.org/bots/api#editmessagecaption"""
            ...

        async def edit_message_media(
            self,
            *,
            business_connection_id: str | None = None,
            chat_id: int | str | None = None,
            message_id: int | None = None,
            inline_message_id: str | None = None,
            media: InputMedia,
            reply_markup: InlineKeyboardMarkup | None = None,
        ) -> Message | Literal[True]:
            """https://core.telegram.org/bots/api#editmessagemedia"""
            ...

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
        ) -> Message | Literal[True]:
            """https://core.telegram.org/bots/api#editmessagelivelocation"""
            ...

        async def stop_message_live_location(
            self,
            *,
            business_connection_id: str | None = None,
            chat_id: int | str | None = None,
            message_id: int | None = None,
            inline_message_id: str | None = None,
            reply_markup: InlineKeyboardMarkup | None = None,
        ) -> Message | Literal[True]:
            """https://core.telegram.org/bots/api#stopmessagelivelocation"""
            ...

        async def edit_message_checklist(
            self,
            *,
            business_connection_id: str,
            chat_id: int | str,
            message_id: int,
            checklist: InputChecklist,
            reply_markup: InlineKeyboardMarkup | None = None,
        ) -> Message:
            """https://core.telegram.org/bots/api#editmessagechecklist"""
            ...

        async def edit_message_widget_data(
            self,
            *,
            chat_id: int | str | None = None,
            message_id: int | None = None,
            inline_message_id: str | None = None,
            public_data: str | None = None,
            chat_data: str | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#editmessagewidgetdata"""
            ...

        async def edit_shared_widget_data(
            self,
            *,
            widget_id: str,
            public_data: str,
            cache_time: int | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#editsharedwidgetdata"""
            ...

        async def edit_message_reply_markup(
            self,
            *,
            business_connection_id: str | None = None,
            chat_id: int | str | None = None,
            message_id: int | None = None,
            inline_message_id: str | None = None,
            reply_markup: InlineKeyboardMarkup | None = None,
        ) -> Message | Literal[True]:
            """https://core.telegram.org/bots/api#editmessagereplymarkup"""
            ...

        async def stop_poll(
            self,
            *,
            business_connection_id: str | None = None,
            chat_id: int | str,
            message_id: int,
            reply_markup: InlineKeyboardMarkup | None = None,
        ) -> Poll:
            """https://core.telegram.org/bots/api#stoppoll"""
            ...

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
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#editephemeralmessagetext"""
            ...

        async def edit_ephemeral_message_media(
            self,
            *,
            chat_id: int | str,
            receiver_user_id: int,
            ephemeral_message_id: int,
            media: InputMedia,
            reply_markup: InlineKeyboardMarkup | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#editephemeralmessagemedia"""
            ...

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
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#editephemeralmessagecaption"""
            ...

        async def edit_ephemeral_message_reply_markup(
            self,
            *,
            chat_id: int | str,
            receiver_user_id: int,
            ephemeral_message_id: int,
            reply_markup: InlineKeyboardMarkup | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#editephemeralmessagereplymarkup"""
            ...

        async def approve_suggested_post(
            self,
            *,
            chat_id: int,
            message_id: int,
            send_date: int | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#approvesuggestedpost"""
            ...

        async def decline_suggested_post(
            self,
            *,
            chat_id: int,
            message_id: int,
            comment: str | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#declinesuggestedpost"""
            ...

        async def delete_message(
            self,
            *,
            chat_id: int | str,
            message_id: int,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#deletemessage"""
            ...

        async def delete_messages(
            self,
            *,
            chat_id: int | str,
            message_ids: list[int],
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#deletemessages"""
            ...

        async def delete_ephemeral_message(
            self,
            *,
            chat_id: int | str,
            receiver_user_id: int,
            ephemeral_message_id: int,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#deleteephemeralmessage"""
            ...

        async def delete_message_reaction(
            self,
            *,
            chat_id: int | str,
            message_id: int,
            user_id: int | None = None,
            actor_chat_id: int | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#deletemessagereaction"""
            ...

        async def delete_all_message_reactions(
            self,
            *,
            chat_id: int | str,
            user_id: int | None = None,
            actor_chat_id: int | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#deleteallmessagereactions"""
            ...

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
        ) -> Message:
            """https://core.telegram.org/bots/api#sendsticker"""
            ...

        async def get_sticker_set(
            self,
            *,
            name: str,
        ) -> StickerSet:
            """https://core.telegram.org/bots/api#getstickerset"""
            ...

        async def get_custom_emoji_stickers(
            self,
            *,
            custom_emoji_ids: list[str],
        ) -> list[Sticker]:
            """https://core.telegram.org/bots/api#getcustomemojistickers"""
            ...

        async def upload_sticker_file(
            self,
            *,
            user_id: int,
            sticker: InputFile,
            sticker_format: Literal["static", "animated", "video"],
        ) -> File:
            """https://core.telegram.org/bots/api#uploadstickerfile"""
            ...

        async def create_new_sticker_set(
            self,
            *,
            user_id: int,
            name: str,
            title: str,
            stickers: list[InputSticker],
            sticker_type: Literal["regular", "mask", "custom_emoji"] | None = None,
            needs_repainting: bool | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#createnewstickerset"""
            ...

        async def add_sticker_to_set(
            self,
            *,
            user_id: int,
            name: str,
            sticker: InputSticker,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#addstickertoset"""
            ...

        async def set_sticker_position_in_set(
            self,
            *,
            sticker: str,
            position: int,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#setstickerpositioninset"""
            ...

        async def delete_sticker_from_set(
            self,
            *,
            sticker: str,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#deletestickerfromset"""
            ...

        async def replace_sticker_in_set(
            self,
            *,
            user_id: int,
            name: str,
            old_sticker: str,
            sticker: InputSticker,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#replacestickerinset"""
            ...

        async def set_sticker_emoji_list(
            self,
            *,
            sticker: str,
            emoji_list: list[str],
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#setstickeremojilist"""
            ...

        async def set_sticker_keywords(
            self,
            *,
            sticker: str,
            keywords: list[str] | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#setstickerkeywords"""
            ...

        async def set_sticker_mask_position(
            self,
            *,
            sticker: str,
            mask_position: MaskPosition | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#setstickermaskposition"""
            ...

        async def set_sticker_set_title(
            self,
            *,
            name: str,
            title: str,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#setstickersettitle"""
            ...

        async def set_sticker_set_thumbnail(
            self,
            *,
            name: str,
            user_id: int,
            thumbnail: InputFile | str | None = None,
            format: Literal["static", "animated", "video"],
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#setstickersetthumbnail"""
            ...

        async def set_custom_emoji_sticker_set_thumbnail(
            self,
            *,
            name: str,
            custom_emoji_id: str | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#setcustomemojistickersetthumbnail"""
            ...

        async def delete_sticker_set(
            self,
            *,
            name: str,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#deletestickerset"""
            ...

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
        ) -> Message:
            """https://core.telegram.org/bots/api#sendrichmessage"""
            ...

        async def send_rich_message_draft(
            self,
            *,
            chat_id: int,
            message_thread_id: int | None = None,
            draft_id: int,
            rich_message: InputRichMessage,
            can_stop: bool | None = None,
            keep_on_stop: bool | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#sendrichmessagedraft"""
            ...

        async def answer_inline_query(
            self,
            *,
            inline_query_id: str,
            results: list[InlineQueryResult],
            cache_time: int | None = None,
            is_personal: bool | None = None,
            next_offset: str | None = None,
            button: InlineQueryResultsButton | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#answerinlinequery"""
            ...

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
        ) -> Message:
            """https://core.telegram.org/bots/api#sendinvoice"""
            ...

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
        ) -> str:
            """https://core.telegram.org/bots/api#createinvoicelink"""
            ...

        async def answer_shipping_query(
            self,
            *,
            shipping_query_id: str,
            ok: bool,
            shipping_options: list[ShippingOption] | None = None,
            error_message: str | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#answershippingquery"""
            ...

        async def answer_pre_checkout_query(
            self,
            *,
            pre_checkout_query_id: str,
            ok: bool,
            error_message: str | None = None,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#answerprecheckoutquery"""
            ...

        async def get_my_star_balance(self) -> StarAmount:
            """https://core.telegram.org/bots/api#getmystarbalance"""
            ...

        async def get_star_transactions(
            self,
            *,
            offset: int | None = None,
            limit: int | None = None,
        ) -> StarTransactions:
            """https://core.telegram.org/bots/api#getstartransactions"""
            ...

        async def refund_star_payment(
            self,
            *,
            user_id: int,
            telegram_payment_charge_id: str,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#refundstarpayment"""
            ...

        async def edit_user_star_subscription(
            self,
            *,
            user_id: int,
            telegram_payment_charge_id: str,
            is_canceled: bool,
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#edituserstarsubscription"""
            ...

        async def set_passport_data_errors(
            self,
            *,
            user_id: int,
            errors: list[PassportElementError],
        ) -> Literal[True]:
            """https://core.telegram.org/bots/api#setpassportdataerrors"""
            ...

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
        ) -> Message:
            """https://core.telegram.org/bots/api#sendgame"""
            ...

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
        ) -> Message | Literal[True]:
            """https://core.telegram.org/bots/api#setgamescore"""
            ...

        async def get_game_high_scores(
            self,
            *,
            user_id: int,
            chat_id: int | None = None,
            message_id: int | None = None,
            inline_message_id: str | None = None,
        ) -> list[GameHighScore]:
            """https://core.telegram.org/bots/api#getgamehighscores"""
            ...
