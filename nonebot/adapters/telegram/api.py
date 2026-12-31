# Telegram Bot API 10.5，由 scripts/generate.py 生成。
from typing import Literal
from functools import cache

from pydantic import TypeAdapter

from nonebot.adapters import Bot as BaseBot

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

_type_adapter = cache(TypeAdapter)


def _exclude_none(**params: object) -> dict[str, object]:
    return {k: v for k, v in params.items() if v is not None}


class API(BaseBot):
    async def get_updates(
        self,
        *,
        offset: int | None = None,
        limit: int | None = None,
        timeout: int | None = None,  # noqa: ASYNC109 - Telegram long polling parameter
        allowed_updates: list[str] | None = None,
    ) -> list[Update]:
        """https://core.telegram.org/bots/api#getupdates"""
        response = await self.call_api(
            "getUpdates",
            **_exclude_none(
                offset=offset,
                limit=limit,
                timeout=timeout,
                allowed_updates=allowed_updates,
            ),
        )
        return _type_adapter(list[Update]).validate_python(response)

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
        response = await self.call_api(
            "setWebhook",
            **_exclude_none(
                url=url,
                certificate=certificate,
                ip_address=ip_address,
                max_connections=max_connections,
                allowed_updates=allowed_updates,
                drop_pending_updates=drop_pending_updates,
                secret_token=secret_token,
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def delete_webhook(
        self,
        *,
        drop_pending_updates: bool | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deletewebhook"""
        response = await self.call_api(
            "deleteWebhook", **_exclude_none(drop_pending_updates=drop_pending_updates)
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def get_webhook_info(self) -> WebhookInfo:
        """https://core.telegram.org/bots/api#getwebhookinfo"""
        response = await self.call_api("getWebhookInfo")
        return WebhookInfo.model_validate(response)

    async def get_me(self) -> BotFullInfo:
        """https://core.telegram.org/bots/api#getme"""
        response = await self.call_api("getMe")
        return BotFullInfo.model_validate(response)

    async def log_out(self) -> Literal[True]:
        """https://core.telegram.org/bots/api#logout"""
        response = await self.call_api("logOut")
        return _type_adapter(Literal[True]).validate_python(response)

    async def close(self) -> Literal[True]:
        """https://core.telegram.org/bots/api#close"""
        response = await self.call_api("close")
        return _type_adapter(Literal[True]).validate_python(response)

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
        response = await self.call_api(
            "sendMessage",
            **_exclude_none(
                business_connection_id=business_connection_id,
                chat_id=chat_id,
                message_thread_id=message_thread_id,
                direct_messages_topic_id=direct_messages_topic_id,
                ephemeral_message_parameters=ephemeral_message_parameters,
                text=text,
                parse_mode=parse_mode,
                entities=entities,
                link_preview_options=link_preview_options,
                disable_notification=disable_notification,
                protect_content=protect_content,
                allow_paid_broadcast=allow_paid_broadcast,
                message_effect_id=message_effect_id,
                suggested_post_parameters=suggested_post_parameters,
                reply_parameters=reply_parameters,
                reply_markup=reply_markup,
            ),
        )
        return Message.model_validate(response)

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
        response = await self.call_api(
            "forwardMessage",
            **_exclude_none(
                chat_id=chat_id,
                message_thread_id=message_thread_id,
                direct_messages_topic_id=direct_messages_topic_id,
                from_chat_id=from_chat_id,
                video_start_timestamp=video_start_timestamp,
                disable_notification=disable_notification,
                protect_content=protect_content,
                message_effect_id=message_effect_id,
                suggested_post_parameters=suggested_post_parameters,
                message_id=message_id,
            ),
        )
        return Message.model_validate(response)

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
        response = await self.call_api(
            "forwardMessages",
            **_exclude_none(
                chat_id=chat_id,
                message_thread_id=message_thread_id,
                direct_messages_topic_id=direct_messages_topic_id,
                from_chat_id=from_chat_id,
                message_ids=message_ids,
                disable_notification=disable_notification,
                protect_content=protect_content,
            ),
        )
        return _type_adapter(list[MessageId]).validate_python(response)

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
        response = await self.call_api(
            "copyMessage",
            **_exclude_none(
                chat_id=chat_id,
                message_thread_id=message_thread_id,
                direct_messages_topic_id=direct_messages_topic_id,
                from_chat_id=from_chat_id,
                message_id=message_id,
                video_start_timestamp=video_start_timestamp,
                caption=caption,
                parse_mode=parse_mode,
                caption_entities=caption_entities,
                show_caption_above_media=show_caption_above_media,
                disable_notification=disable_notification,
                protect_content=protect_content,
                allow_paid_broadcast=allow_paid_broadcast,
                message_effect_id=message_effect_id,
                suggested_post_parameters=suggested_post_parameters,
                reply_parameters=reply_parameters,
                reply_markup=reply_markup,
            ),
        )
        return MessageId.model_validate(response)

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
        response = await self.call_api(
            "copyMessages",
            **_exclude_none(
                chat_id=chat_id,
                message_thread_id=message_thread_id,
                direct_messages_topic_id=direct_messages_topic_id,
                from_chat_id=from_chat_id,
                message_ids=message_ids,
                disable_notification=disable_notification,
                protect_content=protect_content,
                remove_caption=remove_caption,
            ),
        )
        return _type_adapter(list[MessageId]).validate_python(response)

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
        response = await self.call_api(
            "sendPhoto",
            **_exclude_none(
                business_connection_id=business_connection_id,
                chat_id=chat_id,
                message_thread_id=message_thread_id,
                direct_messages_topic_id=direct_messages_topic_id,
                ephemeral_message_parameters=ephemeral_message_parameters,
                photo=photo,
                caption=caption,
                parse_mode=parse_mode,
                caption_entities=caption_entities,
                show_caption_above_media=show_caption_above_media,
                has_spoiler=has_spoiler,
                disable_notification=disable_notification,
                protect_content=protect_content,
                allow_paid_broadcast=allow_paid_broadcast,
                message_effect_id=message_effect_id,
                suggested_post_parameters=suggested_post_parameters,
                reply_parameters=reply_parameters,
                reply_markup=reply_markup,
            ),
        )
        return Message.model_validate(response)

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
        response = await self.call_api(
            "sendLivePhoto",
            **_exclude_none(
                business_connection_id=business_connection_id,
                chat_id=chat_id,
                message_thread_id=message_thread_id,
                direct_messages_topic_id=direct_messages_topic_id,
                ephemeral_message_parameters=ephemeral_message_parameters,
                live_photo=live_photo,
                photo=photo,
                caption=caption,
                parse_mode=parse_mode,
                caption_entities=caption_entities,
                show_caption_above_media=show_caption_above_media,
                has_spoiler=has_spoiler,
                disable_notification=disable_notification,
                protect_content=protect_content,
                allow_paid_broadcast=allow_paid_broadcast,
                message_effect_id=message_effect_id,
                suggested_post_parameters=suggested_post_parameters,
                reply_parameters=reply_parameters,
                reply_markup=reply_markup,
            ),
        )
        return Message.model_validate(response)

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
        response = await self.call_api(
            "sendAudio",
            **_exclude_none(
                business_connection_id=business_connection_id,
                chat_id=chat_id,
                message_thread_id=message_thread_id,
                direct_messages_topic_id=direct_messages_topic_id,
                ephemeral_message_parameters=ephemeral_message_parameters,
                audio=audio,
                caption=caption,
                parse_mode=parse_mode,
                caption_entities=caption_entities,
                duration=duration,
                performer=performer,
                title=title,
                thumbnail=thumbnail,
                disable_notification=disable_notification,
                protect_content=protect_content,
                allow_paid_broadcast=allow_paid_broadcast,
                message_effect_id=message_effect_id,
                suggested_post_parameters=suggested_post_parameters,
                reply_parameters=reply_parameters,
                reply_markup=reply_markup,
            ),
        )
        return Message.model_validate(response)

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
        response = await self.call_api(
            "sendDocument",
            **_exclude_none(
                business_connection_id=business_connection_id,
                chat_id=chat_id,
                message_thread_id=message_thread_id,
                direct_messages_topic_id=direct_messages_topic_id,
                ephemeral_message_parameters=ephemeral_message_parameters,
                document=document,
                thumbnail=thumbnail,
                caption=caption,
                parse_mode=parse_mode,
                caption_entities=caption_entities,
                disable_content_type_detection=disable_content_type_detection,
                disable_notification=disable_notification,
                protect_content=protect_content,
                allow_paid_broadcast=allow_paid_broadcast,
                message_effect_id=message_effect_id,
                suggested_post_parameters=suggested_post_parameters,
                reply_parameters=reply_parameters,
                reply_markup=reply_markup,
            ),
        )
        return Message.model_validate(response)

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
        response = await self.call_api(
            "sendVideo",
            **_exclude_none(
                business_connection_id=business_connection_id,
                chat_id=chat_id,
                message_thread_id=message_thread_id,
                direct_messages_topic_id=direct_messages_topic_id,
                ephemeral_message_parameters=ephemeral_message_parameters,
                video=video,
                duration=duration,
                width=width,
                height=height,
                thumbnail=thumbnail,
                cover=cover,
                start_timestamp=start_timestamp,
                caption=caption,
                parse_mode=parse_mode,
                caption_entities=caption_entities,
                show_caption_above_media=show_caption_above_media,
                has_spoiler=has_spoiler,
                supports_streaming=supports_streaming,
                disable_notification=disable_notification,
                protect_content=protect_content,
                allow_paid_broadcast=allow_paid_broadcast,
                message_effect_id=message_effect_id,
                suggested_post_parameters=suggested_post_parameters,
                reply_parameters=reply_parameters,
                reply_markup=reply_markup,
            ),
        )
        return Message.model_validate(response)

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
        response = await self.call_api(
            "sendAnimation",
            **_exclude_none(
                business_connection_id=business_connection_id,
                chat_id=chat_id,
                message_thread_id=message_thread_id,
                direct_messages_topic_id=direct_messages_topic_id,
                ephemeral_message_parameters=ephemeral_message_parameters,
                animation=animation,
                duration=duration,
                width=width,
                height=height,
                thumbnail=thumbnail,
                caption=caption,
                parse_mode=parse_mode,
                caption_entities=caption_entities,
                show_caption_above_media=show_caption_above_media,
                has_spoiler=has_spoiler,
                disable_notification=disable_notification,
                protect_content=protect_content,
                allow_paid_broadcast=allow_paid_broadcast,
                message_effect_id=message_effect_id,
                suggested_post_parameters=suggested_post_parameters,
                reply_parameters=reply_parameters,
                reply_markup=reply_markup,
            ),
        )
        return Message.model_validate(response)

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
        response = await self.call_api(
            "sendVoice",
            **_exclude_none(
                business_connection_id=business_connection_id,
                chat_id=chat_id,
                message_thread_id=message_thread_id,
                direct_messages_topic_id=direct_messages_topic_id,
                ephemeral_message_parameters=ephemeral_message_parameters,
                voice=voice,
                caption=caption,
                parse_mode=parse_mode,
                caption_entities=caption_entities,
                duration=duration,
                disable_notification=disable_notification,
                protect_content=protect_content,
                allow_paid_broadcast=allow_paid_broadcast,
                message_effect_id=message_effect_id,
                suggested_post_parameters=suggested_post_parameters,
                reply_parameters=reply_parameters,
                reply_markup=reply_markup,
            ),
        )
        return Message.model_validate(response)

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
        response = await self.call_api(
            "sendVideoNote",
            **_exclude_none(
                business_connection_id=business_connection_id,
                chat_id=chat_id,
                message_thread_id=message_thread_id,
                direct_messages_topic_id=direct_messages_topic_id,
                ephemeral_message_parameters=ephemeral_message_parameters,
                video_note=video_note,
                duration=duration,
                length=length,
                thumbnail=thumbnail,
                disable_notification=disable_notification,
                protect_content=protect_content,
                allow_paid_broadcast=allow_paid_broadcast,
                message_effect_id=message_effect_id,
                suggested_post_parameters=suggested_post_parameters,
                reply_parameters=reply_parameters,
                reply_markup=reply_markup,
            ),
        )
        return Message.model_validate(response)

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
        response = await self.call_api(
            "sendWidget",
            **_exclude_none(
                chat_id=chat_id,
                message_thread_id=message_thread_id,
                html=html,
                width=width,
                height=height,
                public_data=public_data,
                chat_data=chat_data,
                caption=caption,
                parse_mode=parse_mode,
                caption_entities=caption_entities,
                show_caption_above_media=show_caption_above_media,
                allow_queries=allow_queries,
                is_shared=is_shared,
                disable_notification=disable_notification,
                protect_content=protect_content,
                allow_paid_broadcast=allow_paid_broadcast,
                message_effect_id=message_effect_id,
                reply_parameters=reply_parameters,
                reply_markup=reply_markup,
            ),
        )
        return Message.model_validate(response)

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
        response = await self.call_api(
            "sendSharedWidget",
            **_exclude_none(
                chat_id=chat_id,
                message_thread_id=message_thread_id,
                widget_id=widget_id,
                chat_data=chat_data,
                caption=caption,
                parse_mode=parse_mode,
                caption_entities=caption_entities,
                show_caption_above_media=show_caption_above_media,
                disable_notification=disable_notification,
                protect_content=protect_content,
                allow_paid_broadcast=allow_paid_broadcast,
                message_effect_id=message_effect_id,
                reply_parameters=reply_parameters,
                reply_markup=reply_markup,
            ),
        )
        return Message.model_validate(response)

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
        response = await self.call_api(
            "sendPaidMedia",
            **_exclude_none(
                business_connection_id=business_connection_id,
                chat_id=chat_id,
                message_thread_id=message_thread_id,
                direct_messages_topic_id=direct_messages_topic_id,
                star_count=star_count,
                media=media,
                payload=payload,
                caption=caption,
                parse_mode=parse_mode,
                caption_entities=caption_entities,
                show_caption_above_media=show_caption_above_media,
                disable_notification=disable_notification,
                protect_content=protect_content,
                allow_paid_broadcast=allow_paid_broadcast,
                suggested_post_parameters=suggested_post_parameters,
                reply_parameters=reply_parameters,
                reply_markup=reply_markup,
            ),
        )
        return Message.model_validate(response)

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
        response = await self.call_api(
            "sendMediaGroup",
            **_exclude_none(
                business_connection_id=business_connection_id,
                chat_id=chat_id,
                message_thread_id=message_thread_id,
                direct_messages_topic_id=direct_messages_topic_id,
                media=media,
                disable_notification=disable_notification,
                protect_content=protect_content,
                allow_paid_broadcast=allow_paid_broadcast,
                message_effect_id=message_effect_id,
                reply_parameters=reply_parameters,
            ),
        )
        return _type_adapter(list[Message]).validate_python(response)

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
        response = await self.call_api(
            "sendLocation",
            **_exclude_none(
                business_connection_id=business_connection_id,
                chat_id=chat_id,
                message_thread_id=message_thread_id,
                direct_messages_topic_id=direct_messages_topic_id,
                ephemeral_message_parameters=ephemeral_message_parameters,
                latitude=latitude,
                longitude=longitude,
                horizontal_accuracy=horizontal_accuracy,
                live_period=live_period,
                heading=heading,
                proximity_alert_radius=proximity_alert_radius,
                disable_notification=disable_notification,
                protect_content=protect_content,
                allow_paid_broadcast=allow_paid_broadcast,
                message_effect_id=message_effect_id,
                suggested_post_parameters=suggested_post_parameters,
                reply_parameters=reply_parameters,
                reply_markup=reply_markup,
            ),
        )
        return Message.model_validate(response)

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
        response = await self.call_api(
            "sendVenue",
            **_exclude_none(
                business_connection_id=business_connection_id,
                chat_id=chat_id,
                message_thread_id=message_thread_id,
                direct_messages_topic_id=direct_messages_topic_id,
                ephemeral_message_parameters=ephemeral_message_parameters,
                latitude=latitude,
                longitude=longitude,
                title=title,
                address=address,
                foursquare_id=foursquare_id,
                foursquare_type=foursquare_type,
                google_place_id=google_place_id,
                google_place_type=google_place_type,
                disable_notification=disable_notification,
                protect_content=protect_content,
                allow_paid_broadcast=allow_paid_broadcast,
                message_effect_id=message_effect_id,
                suggested_post_parameters=suggested_post_parameters,
                reply_parameters=reply_parameters,
                reply_markup=reply_markup,
            ),
        )
        return Message.model_validate(response)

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
        response = await self.call_api(
            "sendContact",
            **_exclude_none(
                business_connection_id=business_connection_id,
                chat_id=chat_id,
                message_thread_id=message_thread_id,
                direct_messages_topic_id=direct_messages_topic_id,
                ephemeral_message_parameters=ephemeral_message_parameters,
                phone_number=phone_number,
                first_name=first_name,
                last_name=last_name,
                vcard=vcard,
                disable_notification=disable_notification,
                protect_content=protect_content,
                allow_paid_broadcast=allow_paid_broadcast,
                message_effect_id=message_effect_id,
                suggested_post_parameters=suggested_post_parameters,
                reply_parameters=reply_parameters,
                reply_markup=reply_markup,
            ),
        )
        return Message.model_validate(response)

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
        response = await self.call_api(
            "sendPoll",
            **_exclude_none(
                business_connection_id=business_connection_id,
                chat_id=chat_id,
                message_thread_id=message_thread_id,
                question=question,
                question_parse_mode=question_parse_mode,
                question_entities=question_entities,
                options=options,
                is_anonymous=is_anonymous,
                type=type,
                allows_multiple_answers=allows_multiple_answers,
                allows_revoting=allows_revoting,
                shuffle_options=shuffle_options,
                allow_adding_options=allow_adding_options,
                hide_results_until_closes=hide_results_until_closes,
                members_only=members_only,
                country_codes=country_codes,
                correct_option_ids=correct_option_ids,
                explanation=explanation,
                explanation_parse_mode=explanation_parse_mode,
                explanation_entities=explanation_entities,
                explanation_media=explanation_media,
                open_period=open_period,
                close_date=close_date,
                is_closed=is_closed,
                description=description,
                description_parse_mode=description_parse_mode,
                description_entities=description_entities,
                media=media,
                disable_notification=disable_notification,
                protect_content=protect_content,
                allow_paid_broadcast=allow_paid_broadcast,
                message_effect_id=message_effect_id,
                reply_parameters=reply_parameters,
                reply_markup=reply_markup,
            ),
        )
        return Message.model_validate(response)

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
        response = await self.call_api(
            "sendChecklist",
            **_exclude_none(
                business_connection_id=business_connection_id,
                chat_id=chat_id,
                checklist=checklist,
                disable_notification=disable_notification,
                protect_content=protect_content,
                message_effect_id=message_effect_id,
                reply_parameters=reply_parameters,
                reply_markup=reply_markup,
            ),
        )
        return Message.model_validate(response)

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
        response = await self.call_api(
            "sendDice",
            **_exclude_none(
                business_connection_id=business_connection_id,
                chat_id=chat_id,
                message_thread_id=message_thread_id,
                direct_messages_topic_id=direct_messages_topic_id,
                emoji=emoji,
                disable_notification=disable_notification,
                protect_content=protect_content,
                allow_paid_broadcast=allow_paid_broadcast,
                message_effect_id=message_effect_id,
                suggested_post_parameters=suggested_post_parameters,
                reply_parameters=reply_parameters,
                reply_markup=reply_markup,
            ),
        )
        return Message.model_validate(response)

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
        response = await self.call_api(
            "sendMessageDraft",
            **_exclude_none(
                chat_id=chat_id,
                message_thread_id=message_thread_id,
                draft_id=draft_id,
                text=text,
                parse_mode=parse_mode,
                entities=entities,
                can_stop=can_stop,
                keep_on_stop=keep_on_stop,
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def send_chat_action(
        self,
        *,
        business_connection_id: str | None = None,
        chat_id: int | str,
        message_thread_id: int | None = None,
        action: ChatActionType,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#sendchataction"""
        response = await self.call_api(
            "sendChatAction",
            **_exclude_none(
                business_connection_id=business_connection_id,
                chat_id=chat_id,
                message_thread_id=message_thread_id,
                action=action,
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_message_reaction(
        self,
        *,
        chat_id: int | str,
        message_id: int,
        reaction: list[ReactionType] | None = None,
        is_big: bool | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setmessagereaction"""
        response = await self.call_api(
            "setMessageReaction",
            **_exclude_none(
                chat_id=chat_id, message_id=message_id, reaction=reaction, is_big=is_big
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def get_user_profile_photos(
        self,
        *,
        user_id: int,
        offset: int | None = None,
        limit: int | None = None,
    ) -> UserProfilePhotos:
        """https://core.telegram.org/bots/api#getuserprofilephotos"""
        response = await self.call_api(
            "getUserProfilePhotos",
            **_exclude_none(user_id=user_id, offset=offset, limit=limit),
        )
        return UserProfilePhotos.model_validate(response)

    async def get_user_profile_audios(
        self,
        *,
        user_id: int,
        offset: int | None = None,
        limit: int | None = None,
    ) -> UserProfileAudios:
        """https://core.telegram.org/bots/api#getuserprofileaudios"""
        response = await self.call_api(
            "getUserProfileAudios",
            **_exclude_none(user_id=user_id, offset=offset, limit=limit),
        )
        return UserProfileAudios.model_validate(response)

    async def set_user_emoji_status(
        self,
        *,
        user_id: int,
        emoji_status_custom_emoji_id: str | None = None,
        emoji_status_expiration_date: int | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setuseremojistatus"""
        response = await self.call_api(
            "setUserEmojiStatus",
            **_exclude_none(
                user_id=user_id,
                emoji_status_custom_emoji_id=emoji_status_custom_emoji_id,
                emoji_status_expiration_date=emoji_status_expiration_date,
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def get_file(
        self,
        *,
        file_id: str,
    ) -> File:
        """https://core.telegram.org/bots/api#getfile"""
        response = await self.call_api("getFile", file_id=file_id)
        return File.model_validate(response)

    async def ban_chat_member(
        self,
        *,
        chat_id: int | str,
        user_id: int,
        until_date: int | None = None,
        revoke_messages: bool | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#banchatmember"""
        response = await self.call_api(
            "banChatMember",
            **_exclude_none(
                chat_id=chat_id,
                user_id=user_id,
                until_date=until_date,
                revoke_messages=revoke_messages,
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def unban_chat_member(
        self,
        *,
        chat_id: int | str,
        user_id: int,
        only_if_banned: bool | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#unbanchatmember"""
        response = await self.call_api(
            "unbanChatMember",
            **_exclude_none(
                chat_id=chat_id, user_id=user_id, only_if_banned=only_if_banned
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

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
        response = await self.call_api(
            "restrictChatMember",
            **_exclude_none(
                chat_id=chat_id,
                user_id=user_id,
                permissions=permissions,
                use_independent_chat_permissions=use_independent_chat_permissions,
                until_date=until_date,
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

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
        response = await self.call_api(
            "promoteChatMember",
            **_exclude_none(
                chat_id=chat_id,
                user_id=user_id,
                is_anonymous=is_anonymous,
                can_manage_chat=can_manage_chat,
                can_delete_messages=can_delete_messages,
                can_manage_video_chats=can_manage_video_chats,
                can_restrict_members=can_restrict_members,
                can_promote_members=can_promote_members,
                can_change_info=can_change_info,
                can_invite_users=can_invite_users,
                can_post_stories=can_post_stories,
                can_edit_stories=can_edit_stories,
                can_delete_stories=can_delete_stories,
                can_post_messages=can_post_messages,
                can_edit_messages=can_edit_messages,
                can_pin_messages=can_pin_messages,
                can_manage_topics=can_manage_topics,
                can_manage_direct_messages=can_manage_direct_messages,
                can_manage_tags=can_manage_tags,
                can_send_welcome_messages=can_send_welcome_messages,
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_chat_administrator_custom_title(
        self,
        *,
        chat_id: int | str,
        user_id: int,
        custom_title: str,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setchatadministratorcustomtitle"""
        response = await self.call_api(
            "setChatAdministratorCustomTitle",
            chat_id=chat_id,
            user_id=user_id,
            custom_title=custom_title,
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_chat_member_tag(
        self,
        *,
        chat_id: int | str,
        user_id: int,
        tag: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setchatmembertag"""
        response = await self.call_api(
            "setChatMemberTag",
            **_exclude_none(chat_id=chat_id, user_id=user_id, tag=tag),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def ban_chat_sender_chat(
        self,
        *,
        chat_id: int | str,
        sender_chat_id: int,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#banchatsenderchat"""
        response = await self.call_api(
            "banChatSenderChat", chat_id=chat_id, sender_chat_id=sender_chat_id
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def unban_chat_sender_chat(
        self,
        *,
        chat_id: int | str,
        sender_chat_id: int,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#unbanchatsenderchat"""
        response = await self.call_api(
            "unbanChatSenderChat", chat_id=chat_id, sender_chat_id=sender_chat_id
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_chat_permissions(
        self,
        *,
        chat_id: int | str,
        permissions: ChatPermissions,
        use_independent_chat_permissions: bool | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setchatpermissions"""
        response = await self.call_api(
            "setChatPermissions",
            **_exclude_none(
                chat_id=chat_id,
                permissions=permissions,
                use_independent_chat_permissions=use_independent_chat_permissions,
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def export_chat_invite_link(
        self,
        *,
        chat_id: int | str,
    ) -> str:
        """https://core.telegram.org/bots/api#exportchatinvitelink"""
        response = await self.call_api("exportChatInviteLink", chat_id=chat_id)
        return _type_adapter(str).validate_python(response)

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
        response = await self.call_api(
            "createChatInviteLink",
            **_exclude_none(
                chat_id=chat_id,
                name=name,
                expire_date=expire_date,
                member_limit=member_limit,
                creates_join_request=creates_join_request,
            ),
        )
        return ChatInviteLink.model_validate(response)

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
        response = await self.call_api(
            "editChatInviteLink",
            **_exclude_none(
                chat_id=chat_id,
                invite_link=invite_link,
                name=name,
                expire_date=expire_date,
                member_limit=member_limit,
                creates_join_request=creates_join_request,
            ),
        )
        return ChatInviteLink.model_validate(response)

    async def create_chat_subscription_invite_link(
        self,
        *,
        chat_id: int | str,
        name: str | None = None,
        subscription_period: int,
        subscription_price: int,
    ) -> ChatInviteLink:
        """https://core.telegram.org/bots/api#createchatsubscriptioninvitelink"""
        response = await self.call_api(
            "createChatSubscriptionInviteLink",
            **_exclude_none(
                chat_id=chat_id,
                name=name,
                subscription_period=subscription_period,
                subscription_price=subscription_price,
            ),
        )
        return ChatInviteLink.model_validate(response)

    async def edit_chat_subscription_invite_link(
        self,
        *,
        chat_id: int | str,
        invite_link: str,
        name: str | None = None,
    ) -> ChatInviteLink:
        """https://core.telegram.org/bots/api#editchatsubscriptioninvitelink"""
        response = await self.call_api(
            "editChatSubscriptionInviteLink",
            **_exclude_none(chat_id=chat_id, invite_link=invite_link, name=name),
        )
        return ChatInviteLink.model_validate(response)

    async def revoke_chat_invite_link(
        self,
        *,
        chat_id: int | str,
        invite_link: str,
    ) -> ChatInviteLink:
        """https://core.telegram.org/bots/api#revokechatinvitelink"""
        response = await self.call_api(
            "revokeChatInviteLink", chat_id=chat_id, invite_link=invite_link
        )
        return ChatInviteLink.model_validate(response)

    async def approve_chat_join_request(
        self,
        *,
        chat_id: int | str,
        user_id: int,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#approvechatjoinrequest"""
        response = await self.call_api(
            "approveChatJoinRequest", chat_id=chat_id, user_id=user_id
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def decline_chat_join_request(
        self,
        *,
        chat_id: int | str,
        user_id: int,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#declinechatjoinrequest"""
        response = await self.call_api(
            "declineChatJoinRequest", chat_id=chat_id, user_id=user_id
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def answer_chat_join_request_query(
        self,
        *,
        chat_join_request_query_id: str,
        result: Literal["approve", "decline", "queue"],
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#answerchatjoinrequestquery"""
        response = await self.call_api(
            "answerChatJoinRequestQuery",
            chat_join_request_query_id=chat_join_request_query_id,
            result=result,
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def send_chat_join_request_web_app(
        self,
        *,
        chat_join_request_query_id: str,
        web_app_url: str,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#sendchatjoinrequestwebapp"""
        response = await self.call_api(
            "sendChatJoinRequestWebApp",
            chat_join_request_query_id=chat_join_request_query_id,
            web_app_url=web_app_url,
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_chat_photo(
        self,
        *,
        chat_id: int | str,
        photo: InputFile,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setchatphoto"""
        response = await self.call_api("setChatPhoto", chat_id=chat_id, photo=photo)
        return _type_adapter(Literal[True]).validate_python(response)

    async def delete_chat_photo(
        self,
        *,
        chat_id: int | str,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deletechatphoto"""
        response = await self.call_api("deleteChatPhoto", chat_id=chat_id)
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_chat_title(
        self,
        *,
        chat_id: int | str,
        title: str,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setchattitle"""
        response = await self.call_api("setChatTitle", chat_id=chat_id, title=title)
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_chat_description(
        self,
        *,
        chat_id: int | str,
        description: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setchatdescription"""
        response = await self.call_api(
            "setChatDescription",
            **_exclude_none(chat_id=chat_id, description=description),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def pin_chat_message(
        self,
        *,
        business_connection_id: str | None = None,
        chat_id: int | str,
        message_id: int,
        disable_notification: bool | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#pinchatmessage"""
        response = await self.call_api(
            "pinChatMessage",
            **_exclude_none(
                business_connection_id=business_connection_id,
                chat_id=chat_id,
                message_id=message_id,
                disable_notification=disable_notification,
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def unpin_chat_message(
        self,
        *,
        business_connection_id: str | None = None,
        chat_id: int | str,
        message_id: int | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#unpinchatmessage"""
        response = await self.call_api(
            "unpinChatMessage",
            **_exclude_none(
                business_connection_id=business_connection_id,
                chat_id=chat_id,
                message_id=message_id,
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def unpin_all_chat_messages(
        self,
        *,
        chat_id: int | str,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#unpinallchatmessages"""
        response = await self.call_api("unpinAllChatMessages", chat_id=chat_id)
        return _type_adapter(Literal[True]).validate_python(response)

    async def leave_chat(
        self,
        *,
        chat_id: int | str,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#leavechat"""
        response = await self.call_api("leaveChat", chat_id=chat_id)
        return _type_adapter(Literal[True]).validate_python(response)

    async def get_chat(
        self,
        *,
        chat_id: int | str,
    ) -> ChatFullInfo:
        """https://core.telegram.org/bots/api#getchat"""
        response = await self.call_api("getChat", chat_id=chat_id)
        return ChatFullInfo.model_validate(response)

    async def get_chat_administrators(
        self,
        *,
        chat_id: int | str,
        return_bots: bool | None = None,
    ) -> list[ChatMember]:
        """https://core.telegram.org/bots/api#getchatadministrators"""
        response = await self.call_api(
            "getChatAdministrators",
            **_exclude_none(chat_id=chat_id, return_bots=return_bots),
        )
        return _type_adapter(list[ChatMember]).validate_python(response)

    async def get_chat_member_count(
        self,
        *,
        chat_id: int | str,
    ) -> int:
        """https://core.telegram.org/bots/api#getchatmembercount"""
        response = await self.call_api("getChatMemberCount", chat_id=chat_id)
        return _type_adapter(int).validate_python(response)

    async def get_chat_member(
        self,
        *,
        chat_id: int | str,
        user_id: int,
    ) -> ChatMember:
        """https://core.telegram.org/bots/api#getchatmember"""
        response = await self.call_api(
            "getChatMember", chat_id=chat_id, user_id=user_id
        )
        return _type_adapter(ChatMember).validate_python(response)

    async def get_chat_share_theme_backdrops(self) -> ChatShareThemeBackdrops:
        """https://core.telegram.org/bots/api#getchatsharethemebackdrops"""
        response = await self.call_api("getChatShareThemeBackdrops")
        return ChatShareThemeBackdrops.model_validate(response)

    async def get_user_personal_chat_messages(
        self,
        *,
        user_id: int,
        limit: int,
    ) -> list[Message]:
        """https://core.telegram.org/bots/api#getuserpersonalchatmessages"""
        response = await self.call_api(
            "getUserPersonalChatMessages", user_id=user_id, limit=limit
        )
        return _type_adapter(list[Message]).validate_python(response)

    async def set_chat_sticker_set(
        self,
        *,
        chat_id: int | str,
        sticker_set_name: str,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setchatstickerset"""
        response = await self.call_api(
            "setChatStickerSet", chat_id=chat_id, sticker_set_name=sticker_set_name
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def delete_chat_sticker_set(
        self,
        *,
        chat_id: int | str,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deletechatstickerset"""
        response = await self.call_api("deleteChatStickerSet", chat_id=chat_id)
        return _type_adapter(Literal[True]).validate_python(response)

    async def get_forum_topic_icon_stickers(self) -> list[Sticker]:
        """https://core.telegram.org/bots/api#getforumtopiciconstickers"""
        response = await self.call_api("getForumTopicIconStickers")
        return _type_adapter(list[Sticker]).validate_python(response)

    async def create_forum_topic(
        self,
        *,
        chat_id: int | str,
        name: str,
        icon_color: int | None = None,
        icon_custom_emoji_id: str | None = None,
    ) -> ForumTopic:
        """https://core.telegram.org/bots/api#createforumtopic"""
        response = await self.call_api(
            "createForumTopic",
            **_exclude_none(
                chat_id=chat_id,
                name=name,
                icon_color=icon_color,
                icon_custom_emoji_id=icon_custom_emoji_id,
            ),
        )
        return ForumTopic.model_validate(response)

    async def edit_forum_topic(
        self,
        *,
        chat_id: int | str,
        message_thread_id: int,
        name: str | None = None,
        icon_custom_emoji_id: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#editforumtopic"""
        response = await self.call_api(
            "editForumTopic",
            **_exclude_none(
                chat_id=chat_id,
                message_thread_id=message_thread_id,
                name=name,
                icon_custom_emoji_id=icon_custom_emoji_id,
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def close_forum_topic(
        self,
        *,
        chat_id: int | str,
        message_thread_id: int,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#closeforumtopic"""
        response = await self.call_api(
            "closeForumTopic", chat_id=chat_id, message_thread_id=message_thread_id
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def reopen_forum_topic(
        self,
        *,
        chat_id: int | str,
        message_thread_id: int,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#reopenforumtopic"""
        response = await self.call_api(
            "reopenForumTopic", chat_id=chat_id, message_thread_id=message_thread_id
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def delete_forum_topic(
        self,
        *,
        chat_id: int | str,
        message_thread_id: int,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deleteforumtopic"""
        response = await self.call_api(
            "deleteForumTopic", chat_id=chat_id, message_thread_id=message_thread_id
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def unpin_all_forum_topic_messages(
        self,
        *,
        chat_id: int | str,
        message_thread_id: int,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#unpinallforumtopicmessages"""
        response = await self.call_api(
            "unpinAllForumTopicMessages",
            chat_id=chat_id,
            message_thread_id=message_thread_id,
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def edit_general_forum_topic(
        self,
        *,
        chat_id: int | str,
        name: str,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#editgeneralforumtopic"""
        response = await self.call_api(
            "editGeneralForumTopic", chat_id=chat_id, name=name
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def close_general_forum_topic(
        self,
        *,
        chat_id: int | str,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#closegeneralforumtopic"""
        response = await self.call_api("closeGeneralForumTopic", chat_id=chat_id)
        return _type_adapter(Literal[True]).validate_python(response)

    async def reopen_general_forum_topic(
        self,
        *,
        chat_id: int | str,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#reopengeneralforumtopic"""
        response = await self.call_api("reopenGeneralForumTopic", chat_id=chat_id)
        return _type_adapter(Literal[True]).validate_python(response)

    async def hide_general_forum_topic(
        self,
        *,
        chat_id: int | str,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#hidegeneralforumtopic"""
        response = await self.call_api("hideGeneralForumTopic", chat_id=chat_id)
        return _type_adapter(Literal[True]).validate_python(response)

    async def unhide_general_forum_topic(
        self,
        *,
        chat_id: int | str,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#unhidegeneralforumtopic"""
        response = await self.call_api("unhideGeneralForumTopic", chat_id=chat_id)
        return _type_adapter(Literal[True]).validate_python(response)

    async def unpin_all_general_forum_topic_messages(
        self,
        *,
        chat_id: int | str,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#unpinallgeneralforumtopicmessages"""
        response = await self.call_api(
            "unpinAllGeneralForumTopicMessages", chat_id=chat_id
        )
        return _type_adapter(Literal[True]).validate_python(response)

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
        response = await self.call_api(
            "answerCallbackQuery",
            **_exclude_none(
                callback_query_id=callback_query_id,
                text=text,
                show_alert=show_alert,
                url=url,
                cache_time=cache_time,
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def answer_widget_query(
        self,
        *,
        widget_query_id: str,
        data: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#answerwidgetquery"""
        response = await self.call_api(
            "answerWidgetQuery",
            **_exclude_none(widget_query_id=widget_query_id, data=data),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def answer_guest_query(
        self,
        *,
        guest_query_id: str,
        result: InlineQueryResult,
    ) -> SentGuestMessage:
        """https://core.telegram.org/bots/api#answerguestquery"""
        response = await self.call_api(
            "answerGuestQuery", guest_query_id=guest_query_id, result=result
        )
        return SentGuestMessage.model_validate(response)

    async def get_user_chat_boosts(
        self,
        *,
        chat_id: int | str,
        user_id: int,
    ) -> UserChatBoosts:
        """https://core.telegram.org/bots/api#getuserchatboosts"""
        response = await self.call_api(
            "getUserChatBoosts", chat_id=chat_id, user_id=user_id
        )
        return UserChatBoosts.model_validate(response)

    async def get_business_connection(
        self,
        *,
        business_connection_id: str,
    ) -> BusinessConnection:
        """https://core.telegram.org/bots/api#getbusinessconnection"""
        response = await self.call_api(
            "getBusinessConnection", business_connection_id=business_connection_id
        )
        return BusinessConnection.model_validate(response)

    async def get_managed_bot_token(
        self,
        *,
        user_id: int,
    ) -> str:
        """https://core.telegram.org/bots/api#getmanagedbottoken"""
        response = await self.call_api("getManagedBotToken", user_id=user_id)
        return _type_adapter(str).validate_python(response)

    async def replace_managed_bot_token(
        self,
        *,
        user_id: int,
    ) -> str:
        """https://core.telegram.org/bots/api#replacemanagedbottoken"""
        response = await self.call_api("replaceManagedBotToken", user_id=user_id)
        return _type_adapter(str).validate_python(response)

    async def get_managed_bot_access_settings(
        self,
        *,
        user_id: int,
    ) -> BotAccessSettings:
        """https://core.telegram.org/bots/api#getmanagedbotaccesssettings"""
        response = await self.call_api("getManagedBotAccessSettings", user_id=user_id)
        return BotAccessSettings.model_validate(response)

    async def set_managed_bot_access_settings(
        self,
        *,
        user_id: int,
        is_access_restricted: bool,
        added_user_ids: list[int] | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setmanagedbotaccesssettings"""
        response = await self.call_api(
            "setManagedBotAccessSettings",
            **_exclude_none(
                user_id=user_id,
                is_access_restricted=is_access_restricted,
                added_user_ids=added_user_ids,
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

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
        response = await self.call_api(
            "setMySettings",
            **_exclude_none(
                supports_inline_queries=supports_inline_queries,
                inline_query_placeholder=inline_query_placeholder,
                needs_inline_query_location=needs_inline_query_location,
                inline_feedback_share_denominator=inline_feedback_share_denominator,
                can_join_groups=can_join_groups,
                can_read_all_group_messages=can_read_all_group_messages,
                can_connect_to_business=can_connect_to_business,
                can_manage_bots=can_manage_bots,
                supports_guest_queries=supports_guest_queries,
                supports_join_request_queries=supports_join_request_queries,
                has_topics_enabled=has_topics_enabled,
                allows_users_to_create_topics=allows_users_to_create_topics,
                has_topic_sidebar=has_topic_sidebar,
                can_communicate_with_bots=can_communicate_with_bots,
                callback_query_mode=callback_query_mode,
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_my_commands(
        self,
        *,
        commands: list[BotCommand],
        scope: BotCommandScope | None = None,
        language_code: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setmycommands"""
        response = await self.call_api(
            "setMyCommands",
            **_exclude_none(
                commands=commands, scope=scope, language_code=language_code
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def delete_my_commands(
        self,
        *,
        scope: BotCommandScope | None = None,
        language_code: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deletemycommands"""
        response = await self.call_api(
            "deleteMyCommands",
            **_exclude_none(scope=scope, language_code=language_code),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def get_my_commands(
        self,
        *,
        scope: BotCommandScope | None = None,
        language_code: str | None = None,
    ) -> list[BotCommand]:
        """https://core.telegram.org/bots/api#getmycommands"""
        response = await self.call_api(
            "getMyCommands", **_exclude_none(scope=scope, language_code=language_code)
        )
        return _type_adapter(list[BotCommand]).validate_python(response)

    async def set_my_name(
        self,
        *,
        name: str | None = None,
        language_code: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setmyname"""
        response = await self.call_api(
            "setMyName", **_exclude_none(name=name, language_code=language_code)
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def get_my_name(
        self,
        *,
        language_code: str | None = None,
    ) -> BotName:
        """https://core.telegram.org/bots/api#getmyname"""
        response = await self.call_api(
            "getMyName", **_exclude_none(language_code=language_code)
        )
        return BotName.model_validate(response)

    async def set_my_description(
        self,
        *,
        description: str | None = None,
        language_code: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setmydescription"""
        response = await self.call_api(
            "setMyDescription",
            **_exclude_none(description=description, language_code=language_code),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def get_my_description(
        self,
        *,
        language_code: str | None = None,
    ) -> BotDescription:
        """https://core.telegram.org/bots/api#getmydescription"""
        response = await self.call_api(
            "getMyDescription", **_exclude_none(language_code=language_code)
        )
        return BotDescription.model_validate(response)

    async def set_my_short_description(
        self,
        *,
        short_description: str | None = None,
        language_code: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setmyshortdescription"""
        response = await self.call_api(
            "setMyShortDescription",
            **_exclude_none(
                short_description=short_description, language_code=language_code
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def get_my_short_description(
        self,
        *,
        language_code: str | None = None,
    ) -> BotShortDescription:
        """https://core.telegram.org/bots/api#getmyshortdescription"""
        response = await self.call_api(
            "getMyShortDescription", **_exclude_none(language_code=language_code)
        )
        return BotShortDescription.model_validate(response)

    async def set_my_profile_photo(
        self,
        *,
        photo: InputProfilePhoto,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setmyprofilephoto"""
        response = await self.call_api("setMyProfilePhoto", photo=photo)
        return _type_adapter(Literal[True]).validate_python(response)

    async def remove_my_profile_photo(self) -> Literal[True]:
        """https://core.telegram.org/bots/api#removemyprofilephoto"""
        response = await self.call_api("removeMyProfilePhoto")
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_chat_menu_button(
        self,
        *,
        chat_id: int | None = None,
        menu_button: MenuButton | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setchatmenubutton"""
        response = await self.call_api(
            "setChatMenuButton",
            **_exclude_none(chat_id=chat_id, menu_button=menu_button),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def get_chat_menu_button(
        self,
        *,
        chat_id: int | None = None,
    ) -> MenuButton:
        """https://core.telegram.org/bots/api#getchatmenubutton"""
        response = await self.call_api(
            "getChatMenuButton", **_exclude_none(chat_id=chat_id)
        )
        return _type_adapter(MenuButton).validate_python(response)

    async def set_my_default_administrator_rights(
        self,
        *,
        rights: ChatAdministratorRights | None = None,
        for_channels: bool | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setmydefaultadministratorrights"""
        response = await self.call_api(
            "setMyDefaultAdministratorRights",
            **_exclude_none(rights=rights, for_channels=for_channels),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def get_my_default_administrator_rights(
        self,
        *,
        for_channels: bool | None = None,
    ) -> ChatAdministratorRights:
        """https://core.telegram.org/bots/api#getmydefaultadministratorrights"""
        response = await self.call_api(
            "getMyDefaultAdministratorRights",
            **_exclude_none(for_channels=for_channels),
        )
        return ChatAdministratorRights.model_validate(response)

    async def get_available_gifts(self) -> Gifts:
        """https://core.telegram.org/bots/api#getavailablegifts"""
        response = await self.call_api("getAvailableGifts")
        return Gifts.model_validate(response)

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
        response = await self.call_api(
            "sendGift",
            **_exclude_none(
                user_id=user_id,
                chat_id=chat_id,
                gift_id=gift_id,
                pay_for_upgrade=pay_for_upgrade,
                text=text,
                text_parse_mode=text_parse_mode,
                text_entities=text_entities,
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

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
        response = await self.call_api(
            "giftPremiumSubscription",
            **_exclude_none(
                user_id=user_id,
                month_count=month_count,
                star_count=star_count,
                text=text,
                text_parse_mode=text_parse_mode,
                text_entities=text_entities,
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def verify_user(
        self,
        *,
        user_id: int,
        custom_description: str | None = None,
        custom_description_parse_mode: ParseMode | None = None,
        custom_description_entities: list[MessageEntity] | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#verifyuser"""
        response = await self.call_api(
            "verifyUser",
            **_exclude_none(
                user_id=user_id,
                custom_description=custom_description,
                custom_description_parse_mode=custom_description_parse_mode,
                custom_description_entities=custom_description_entities,
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def verify_chat(
        self,
        *,
        chat_id: int | str,
        custom_description: str | None = None,
        custom_description_parse_mode: ParseMode | None = None,
        custom_description_entities: list[MessageEntity] | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#verifychat"""
        response = await self.call_api(
            "verifyChat",
            **_exclude_none(
                chat_id=chat_id,
                custom_description=custom_description,
                custom_description_parse_mode=custom_description_parse_mode,
                custom_description_entities=custom_description_entities,
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def remove_user_verification(
        self,
        *,
        user_id: int,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#removeuserverification"""
        response = await self.call_api("removeUserVerification", user_id=user_id)
        return _type_adapter(Literal[True]).validate_python(response)

    async def remove_chat_verification(
        self,
        *,
        chat_id: int | str,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#removechatverification"""
        response = await self.call_api("removeChatVerification", chat_id=chat_id)
        return _type_adapter(Literal[True]).validate_python(response)

    async def read_business_message(
        self,
        *,
        business_connection_id: str,
        chat_id: int,
        message_id: int,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#readbusinessmessage"""
        response = await self.call_api(
            "readBusinessMessage",
            business_connection_id=business_connection_id,
            chat_id=chat_id,
            message_id=message_id,
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def delete_business_messages(
        self,
        *,
        business_connection_id: str,
        message_ids: list[int],
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deletebusinessmessages"""
        response = await self.call_api(
            "deleteBusinessMessages",
            business_connection_id=business_connection_id,
            message_ids=message_ids,
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_business_account_name(
        self,
        *,
        business_connection_id: str,
        first_name: str,
        last_name: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setbusinessaccountname"""
        response = await self.call_api(
            "setBusinessAccountName",
            **_exclude_none(
                business_connection_id=business_connection_id,
                first_name=first_name,
                last_name=last_name,
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_business_account_username(
        self,
        *,
        business_connection_id: str,
        username: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setbusinessaccountusername"""
        response = await self.call_api(
            "setBusinessAccountUsername",
            **_exclude_none(
                business_connection_id=business_connection_id, username=username
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_business_account_bio(
        self,
        *,
        business_connection_id: str,
        bio: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setbusinessaccountbio"""
        response = await self.call_api(
            "setBusinessAccountBio",
            **_exclude_none(business_connection_id=business_connection_id, bio=bio),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_business_account_profile_photo(
        self,
        *,
        business_connection_id: str,
        photo: InputProfilePhoto,
        is_public: bool | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setbusinessaccountprofilephoto"""
        response = await self.call_api(
            "setBusinessAccountProfilePhoto",
            **_exclude_none(
                business_connection_id=business_connection_id,
                photo=photo,
                is_public=is_public,
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def remove_business_account_profile_photo(
        self,
        *,
        business_connection_id: str,
        is_public: bool | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#removebusinessaccountprofilephoto"""
        response = await self.call_api(
            "removeBusinessAccountProfilePhoto",
            **_exclude_none(
                business_connection_id=business_connection_id, is_public=is_public
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_business_account_gift_settings(
        self,
        *,
        business_connection_id: str,
        show_gift_button: bool,
        accepted_gift_types: AcceptedGiftTypes,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setbusinessaccountgiftsettings"""
        response = await self.call_api(
            "setBusinessAccountGiftSettings",
            business_connection_id=business_connection_id,
            show_gift_button=show_gift_button,
            accepted_gift_types=accepted_gift_types,
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def get_business_account_star_balance(
        self,
        *,
        business_connection_id: str,
    ) -> StarAmount:
        """https://core.telegram.org/bots/api#getbusinessaccountstarbalance"""
        response = await self.call_api(
            "getBusinessAccountStarBalance",
            business_connection_id=business_connection_id,
        )
        return StarAmount.model_validate(response)

    async def transfer_business_account_stars(
        self,
        *,
        business_connection_id: str,
        star_count: int,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#transferbusinessaccountstars"""
        response = await self.call_api(
            "transferBusinessAccountStars",
            business_connection_id=business_connection_id,
            star_count=star_count,
        )
        return _type_adapter(Literal[True]).validate_python(response)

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
        response = await self.call_api(
            "getBusinessAccountGifts",
            **_exclude_none(
                business_connection_id=business_connection_id,
                exclude_unsaved=exclude_unsaved,
                exclude_saved=exclude_saved,
                exclude_unlimited=exclude_unlimited,
                exclude_limited_upgradable=exclude_limited_upgradable,
                exclude_limited_non_upgradable=exclude_limited_non_upgradable,
                exclude_unique=exclude_unique,
                exclude_from_blockchain=exclude_from_blockchain,
                sort_by_price=sort_by_price,
                offset=offset,
                limit=limit,
            ),
        )
        return OwnedGifts.model_validate(response)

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
        response = await self.call_api(
            "getUserGifts",
            **_exclude_none(
                user_id=user_id,
                exclude_unlimited=exclude_unlimited,
                exclude_limited_upgradable=exclude_limited_upgradable,
                exclude_limited_non_upgradable=exclude_limited_non_upgradable,
                exclude_from_blockchain=exclude_from_blockchain,
                exclude_unique=exclude_unique,
                sort_by_price=sort_by_price,
                offset=offset,
                limit=limit,
            ),
        )
        return OwnedGifts.model_validate(response)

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
        response = await self.call_api(
            "getChatGifts",
            **_exclude_none(
                chat_id=chat_id,
                exclude_unsaved=exclude_unsaved,
                exclude_saved=exclude_saved,
                exclude_unlimited=exclude_unlimited,
                exclude_limited_upgradable=exclude_limited_upgradable,
                exclude_limited_non_upgradable=exclude_limited_non_upgradable,
                exclude_from_blockchain=exclude_from_blockchain,
                exclude_unique=exclude_unique,
                sort_by_price=sort_by_price,
                offset=offset,
                limit=limit,
            ),
        )
        return OwnedGifts.model_validate(response)

    async def get_unique_gift(
        self,
        *,
        name: str,
    ) -> UniqueGift:
        """https://core.telegram.org/bots/api#getuniquegift"""
        response = await self.call_api("getUniqueGift", name=name)
        return UniqueGift.model_validate(response)

    async def convert_gift_to_stars(
        self,
        *,
        business_connection_id: str,
        owned_gift_id: str,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#convertgifttostars"""
        response = await self.call_api(
            "convertGiftToStars",
            business_connection_id=business_connection_id,
            owned_gift_id=owned_gift_id,
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def upgrade_gift(
        self,
        *,
        business_connection_id: str,
        owned_gift_id: str,
        keep_original_details: bool | None = None,
        star_count: int | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#upgradegift"""
        response = await self.call_api(
            "upgradeGift",
            **_exclude_none(
                business_connection_id=business_connection_id,
                owned_gift_id=owned_gift_id,
                keep_original_details=keep_original_details,
                star_count=star_count,
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def transfer_gift(
        self,
        *,
        business_connection_id: str,
        owned_gift_id: str,
        new_owner_chat_id: int,
        star_count: int | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#transfergift"""
        response = await self.call_api(
            "transferGift",
            **_exclude_none(
                business_connection_id=business_connection_id,
                owned_gift_id=owned_gift_id,
                new_owner_chat_id=new_owner_chat_id,
                star_count=star_count,
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def delete_business_account_gift(
        self,
        *,
        business_connection_id: str,
        owned_gift_id: str,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deletebusinessaccountgift"""
        response = await self.call_api(
            "deleteBusinessAccountGift",
            business_connection_id=business_connection_id,
            owned_gift_id=owned_gift_id,
        )
        return _type_adapter(Literal[True]).validate_python(response)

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
        response = await self.call_api(
            "postStory",
            **_exclude_none(
                business_connection_id=business_connection_id,
                content=content,
                active_period=active_period,
                caption=caption,
                parse_mode=parse_mode,
                caption_entities=caption_entities,
                areas=areas,
                post_to_chat_page=post_to_chat_page,
                protect_content=protect_content,
            ),
        )
        return Story.model_validate(response)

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
        response = await self.call_api(
            "repostStory",
            **_exclude_none(
                business_connection_id=business_connection_id,
                from_chat_id=from_chat_id,
                from_story_id=from_story_id,
                active_period=active_period,
                post_to_chat_page=post_to_chat_page,
                protect_content=protect_content,
            ),
        )
        return Story.model_validate(response)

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
        response = await self.call_api(
            "editStory",
            **_exclude_none(
                business_connection_id=business_connection_id,
                story_id=story_id,
                content=content,
                caption=caption,
                parse_mode=parse_mode,
                caption_entities=caption_entities,
                areas=areas,
            ),
        )
        return Story.model_validate(response)

    async def delete_story(
        self,
        *,
        business_connection_id: str,
        story_id: int,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deletestory"""
        response = await self.call_api(
            "deleteStory",
            business_connection_id=business_connection_id,
            story_id=story_id,
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def answer_web_app_query(
        self,
        *,
        web_app_query_id: str,
        result: InlineQueryResult,
    ) -> SentWebAppMessage:
        """https://core.telegram.org/bots/api#answerwebappquery"""
        response = await self.call_api(
            "answerWebAppQuery", web_app_query_id=web_app_query_id, result=result
        )
        return SentWebAppMessage.model_validate(response)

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
        response = await self.call_api(
            "savePreparedInlineMessage",
            **_exclude_none(
                user_id=user_id,
                result=result,
                allow_user_chats=allow_user_chats,
                allow_bot_chats=allow_bot_chats,
                allow_group_chats=allow_group_chats,
                allow_channel_chats=allow_channel_chats,
            ),
        )
        return PreparedInlineMessage.model_validate(response)

    async def save_prepared_keyboard_button(
        self,
        *,
        user_id: int,
        button: KeyboardButton,
    ) -> PreparedKeyboardButton:
        """https://core.telegram.org/bots/api#savepreparedkeyboardbutton"""
        response = await self.call_api(
            "savePreparedKeyboardButton", user_id=user_id, button=button
        )
        return PreparedKeyboardButton.model_validate(response)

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
        response = await self.call_api(
            "editMessageText",
            **_exclude_none(
                business_connection_id=business_connection_id,
                chat_id=chat_id,
                message_id=message_id,
                inline_message_id=inline_message_id,
                text=text,
                parse_mode=parse_mode,
                entities=entities,
                link_preview_options=link_preview_options,
                rich_message=rich_message,
                reply_markup=reply_markup,
            ),
        )
        return _type_adapter(Message | Literal[True]).validate_python(response)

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
        response = await self.call_api(
            "editMessageCaption",
            **_exclude_none(
                business_connection_id=business_connection_id,
                chat_id=chat_id,
                message_id=message_id,
                inline_message_id=inline_message_id,
                caption=caption,
                parse_mode=parse_mode,
                caption_entities=caption_entities,
                show_caption_above_media=show_caption_above_media,
                reply_markup=reply_markup,
            ),
        )
        return _type_adapter(Message | Literal[True]).validate_python(response)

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
        response = await self.call_api(
            "editMessageMedia",
            **_exclude_none(
                business_connection_id=business_connection_id,
                chat_id=chat_id,
                message_id=message_id,
                inline_message_id=inline_message_id,
                media=media,
                reply_markup=reply_markup,
            ),
        )
        return _type_adapter(Message | Literal[True]).validate_python(response)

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
        response = await self.call_api(
            "editMessageLiveLocation",
            **_exclude_none(
                business_connection_id=business_connection_id,
                chat_id=chat_id,
                message_id=message_id,
                inline_message_id=inline_message_id,
                latitude=latitude,
                longitude=longitude,
                live_period=live_period,
                horizontal_accuracy=horizontal_accuracy,
                heading=heading,
                proximity_alert_radius=proximity_alert_radius,
                reply_markup=reply_markup,
            ),
        )
        return _type_adapter(Message | Literal[True]).validate_python(response)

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
        response = await self.call_api(
            "stopMessageLiveLocation",
            **_exclude_none(
                business_connection_id=business_connection_id,
                chat_id=chat_id,
                message_id=message_id,
                inline_message_id=inline_message_id,
                reply_markup=reply_markup,
            ),
        )
        return _type_adapter(Message | Literal[True]).validate_python(response)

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
        response = await self.call_api(
            "editMessageChecklist",
            **_exclude_none(
                business_connection_id=business_connection_id,
                chat_id=chat_id,
                message_id=message_id,
                checklist=checklist,
                reply_markup=reply_markup,
            ),
        )
        return Message.model_validate(response)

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
        response = await self.call_api(
            "editMessageWidgetData",
            **_exclude_none(
                chat_id=chat_id,
                message_id=message_id,
                inline_message_id=inline_message_id,
                public_data=public_data,
                chat_data=chat_data,
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def edit_shared_widget_data(
        self,
        *,
        widget_id: str,
        public_data: str,
        cache_time: int | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#editsharedwidgetdata"""
        response = await self.call_api(
            "editSharedWidgetData",
            **_exclude_none(
                widget_id=widget_id, public_data=public_data, cache_time=cache_time
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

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
        response = await self.call_api(
            "editMessageReplyMarkup",
            **_exclude_none(
                business_connection_id=business_connection_id,
                chat_id=chat_id,
                message_id=message_id,
                inline_message_id=inline_message_id,
                reply_markup=reply_markup,
            ),
        )
        return _type_adapter(Message | Literal[True]).validate_python(response)

    async def stop_poll(
        self,
        *,
        business_connection_id: str | None = None,
        chat_id: int | str,
        message_id: int,
        reply_markup: InlineKeyboardMarkup | None = None,
    ) -> Poll:
        """https://core.telegram.org/bots/api#stoppoll"""
        response = await self.call_api(
            "stopPoll",
            **_exclude_none(
                business_connection_id=business_connection_id,
                chat_id=chat_id,
                message_id=message_id,
                reply_markup=reply_markup,
            ),
        )
        return Poll.model_validate(response)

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
        response = await self.call_api(
            "editEphemeralMessageText",
            **_exclude_none(
                chat_id=chat_id,
                receiver_user_id=receiver_user_id,
                ephemeral_message_id=ephemeral_message_id,
                text=text,
                parse_mode=parse_mode,
                entities=entities,
                rich_message=rich_message,
                link_preview_options=link_preview_options,
                reply_markup=reply_markup,
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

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
        response = await self.call_api(
            "editEphemeralMessageMedia",
            **_exclude_none(
                chat_id=chat_id,
                receiver_user_id=receiver_user_id,
                ephemeral_message_id=ephemeral_message_id,
                media=media,
                reply_markup=reply_markup,
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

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
        response = await self.call_api(
            "editEphemeralMessageCaption",
            **_exclude_none(
                chat_id=chat_id,
                receiver_user_id=receiver_user_id,
                ephemeral_message_id=ephemeral_message_id,
                caption=caption,
                parse_mode=parse_mode,
                caption_entities=caption_entities,
                show_caption_above_media=show_caption_above_media,
                reply_markup=reply_markup,
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def edit_ephemeral_message_reply_markup(
        self,
        *,
        chat_id: int | str,
        receiver_user_id: int,
        ephemeral_message_id: int,
        reply_markup: InlineKeyboardMarkup | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#editephemeralmessagereplymarkup"""
        response = await self.call_api(
            "editEphemeralMessageReplyMarkup",
            **_exclude_none(
                chat_id=chat_id,
                receiver_user_id=receiver_user_id,
                ephemeral_message_id=ephemeral_message_id,
                reply_markup=reply_markup,
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def approve_suggested_post(
        self,
        *,
        chat_id: int,
        message_id: int,
        send_date: int | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#approvesuggestedpost"""
        response = await self.call_api(
            "approveSuggestedPost",
            **_exclude_none(
                chat_id=chat_id, message_id=message_id, send_date=send_date
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def decline_suggested_post(
        self,
        *,
        chat_id: int,
        message_id: int,
        comment: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#declinesuggestedpost"""
        response = await self.call_api(
            "declineSuggestedPost",
            **_exclude_none(chat_id=chat_id, message_id=message_id, comment=comment),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def delete_message(
        self,
        *,
        chat_id: int | str,
        message_id: int,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deletemessage"""
        response = await self.call_api(
            "deleteMessage", chat_id=chat_id, message_id=message_id
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def delete_messages(
        self,
        *,
        chat_id: int | str,
        message_ids: list[int],
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deletemessages"""
        response = await self.call_api(
            "deleteMessages", chat_id=chat_id, message_ids=message_ids
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def delete_ephemeral_message(
        self,
        *,
        chat_id: int | str,
        receiver_user_id: int,
        ephemeral_message_id: int,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deleteephemeralmessage"""
        response = await self.call_api(
            "deleteEphemeralMessage",
            chat_id=chat_id,
            receiver_user_id=receiver_user_id,
            ephemeral_message_id=ephemeral_message_id,
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def delete_message_reaction(
        self,
        *,
        chat_id: int | str,
        message_id: int,
        user_id: int | None = None,
        actor_chat_id: int | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deletemessagereaction"""
        response = await self.call_api(
            "deleteMessageReaction",
            **_exclude_none(
                chat_id=chat_id,
                message_id=message_id,
                user_id=user_id,
                actor_chat_id=actor_chat_id,
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def delete_all_message_reactions(
        self,
        *,
        chat_id: int | str,
        user_id: int | None = None,
        actor_chat_id: int | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deleteallmessagereactions"""
        response = await self.call_api(
            "deleteAllMessageReactions",
            **_exclude_none(
                chat_id=chat_id, user_id=user_id, actor_chat_id=actor_chat_id
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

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
        response = await self.call_api(
            "sendSticker",
            **_exclude_none(
                business_connection_id=business_connection_id,
                chat_id=chat_id,
                message_thread_id=message_thread_id,
                direct_messages_topic_id=direct_messages_topic_id,
                ephemeral_message_parameters=ephemeral_message_parameters,
                sticker=sticker,
                emoji=emoji,
                disable_notification=disable_notification,
                protect_content=protect_content,
                allow_paid_broadcast=allow_paid_broadcast,
                message_effect_id=message_effect_id,
                suggested_post_parameters=suggested_post_parameters,
                reply_parameters=reply_parameters,
                reply_markup=reply_markup,
            ),
        )
        return Message.model_validate(response)

    async def get_sticker_set(
        self,
        *,
        name: str,
    ) -> StickerSet:
        """https://core.telegram.org/bots/api#getstickerset"""
        response = await self.call_api("getStickerSet", name=name)
        return StickerSet.model_validate(response)

    async def get_custom_emoji_stickers(
        self,
        *,
        custom_emoji_ids: list[str],
    ) -> list[Sticker]:
        """https://core.telegram.org/bots/api#getcustomemojistickers"""
        response = await self.call_api(
            "getCustomEmojiStickers", custom_emoji_ids=custom_emoji_ids
        )
        return _type_adapter(list[Sticker]).validate_python(response)

    async def upload_sticker_file(
        self,
        *,
        user_id: int,
        sticker: InputFile,
        sticker_format: Literal["static", "animated", "video"],
    ) -> File:
        """https://core.telegram.org/bots/api#uploadstickerfile"""
        response = await self.call_api(
            "uploadStickerFile",
            user_id=user_id,
            sticker=sticker,
            sticker_format=sticker_format,
        )
        return File.model_validate(response)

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
        response = await self.call_api(
            "createNewStickerSet",
            **_exclude_none(
                user_id=user_id,
                name=name,
                title=title,
                stickers=stickers,
                sticker_type=sticker_type,
                needs_repainting=needs_repainting,
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def add_sticker_to_set(
        self,
        *,
        user_id: int,
        name: str,
        sticker: InputSticker,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#addstickertoset"""
        response = await self.call_api(
            "addStickerToSet", user_id=user_id, name=name, sticker=sticker
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_sticker_position_in_set(
        self,
        *,
        sticker: str,
        position: int,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setstickerpositioninset"""
        response = await self.call_api(
            "setStickerPositionInSet", sticker=sticker, position=position
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def delete_sticker_from_set(
        self,
        *,
        sticker: str,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deletestickerfromset"""
        response = await self.call_api("deleteStickerFromSet", sticker=sticker)
        return _type_adapter(Literal[True]).validate_python(response)

    async def replace_sticker_in_set(
        self,
        *,
        user_id: int,
        name: str,
        old_sticker: str,
        sticker: InputSticker,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#replacestickerinset"""
        response = await self.call_api(
            "replaceStickerInSet",
            user_id=user_id,
            name=name,
            old_sticker=old_sticker,
            sticker=sticker,
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_sticker_emoji_list(
        self,
        *,
        sticker: str,
        emoji_list: list[str],
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setstickeremojilist"""
        response = await self.call_api(
            "setStickerEmojiList", sticker=sticker, emoji_list=emoji_list
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_sticker_keywords(
        self,
        *,
        sticker: str,
        keywords: list[str] | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setstickerkeywords"""
        response = await self.call_api(
            "setStickerKeywords", **_exclude_none(sticker=sticker, keywords=keywords)
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_sticker_mask_position(
        self,
        *,
        sticker: str,
        mask_position: MaskPosition | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setstickermaskposition"""
        response = await self.call_api(
            "setStickerMaskPosition",
            **_exclude_none(sticker=sticker, mask_position=mask_position),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_sticker_set_title(
        self,
        *,
        name: str,
        title: str,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setstickersettitle"""
        response = await self.call_api("setStickerSetTitle", name=name, title=title)
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_sticker_set_thumbnail(
        self,
        *,
        name: str,
        user_id: int,
        thumbnail: InputFile | str | None = None,
        format: Literal["static", "animated", "video"],
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setstickersetthumbnail"""
        response = await self.call_api(
            "setStickerSetThumbnail",
            **_exclude_none(
                name=name, user_id=user_id, thumbnail=thumbnail, format=format
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_custom_emoji_sticker_set_thumbnail(
        self,
        *,
        name: str,
        custom_emoji_id: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setcustomemojistickersetthumbnail"""
        response = await self.call_api(
            "setCustomEmojiStickerSetThumbnail",
            **_exclude_none(name=name, custom_emoji_id=custom_emoji_id),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def delete_sticker_set(
        self,
        *,
        name: str,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deletestickerset"""
        response = await self.call_api("deleteStickerSet", name=name)
        return _type_adapter(Literal[True]).validate_python(response)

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
        response = await self.call_api(
            "sendRichMessage",
            **_exclude_none(
                business_connection_id=business_connection_id,
                chat_id=chat_id,
                message_thread_id=message_thread_id,
                direct_messages_topic_id=direct_messages_topic_id,
                ephemeral_message_parameters=ephemeral_message_parameters,
                rich_message=rich_message,
                disable_notification=disable_notification,
                protect_content=protect_content,
                allow_paid_broadcast=allow_paid_broadcast,
                message_effect_id=message_effect_id,
                suggested_post_parameters=suggested_post_parameters,
                reply_parameters=reply_parameters,
                reply_markup=reply_markup,
            ),
        )
        return Message.model_validate(response)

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
        response = await self.call_api(
            "sendRichMessageDraft",
            **_exclude_none(
                chat_id=chat_id,
                message_thread_id=message_thread_id,
                draft_id=draft_id,
                rich_message=rich_message,
                can_stop=can_stop,
                keep_on_stop=keep_on_stop,
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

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
        response = await self.call_api(
            "answerInlineQuery",
            **_exclude_none(
                inline_query_id=inline_query_id,
                results=results,
                cache_time=cache_time,
                is_personal=is_personal,
                next_offset=next_offset,
                button=button,
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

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
        response = await self.call_api(
            "sendInvoice",
            **_exclude_none(
                chat_id=chat_id,
                message_thread_id=message_thread_id,
                direct_messages_topic_id=direct_messages_topic_id,
                title=title,
                description=description,
                payload=payload,
                provider_token=provider_token,
                currency=currency,
                prices=prices,
                max_tip_amount=max_tip_amount,
                suggested_tip_amounts=suggested_tip_amounts,
                start_parameter=start_parameter,
                provider_data=provider_data,
                photo_url=photo_url,
                photo_size=photo_size,
                photo_width=photo_width,
                photo_height=photo_height,
                need_name=need_name,
                need_phone_number=need_phone_number,
                need_email=need_email,
                need_shipping_address=need_shipping_address,
                send_phone_number_to_provider=send_phone_number_to_provider,
                send_email_to_provider=send_email_to_provider,
                is_flexible=is_flexible,
                disable_notification=disable_notification,
                protect_content=protect_content,
                allow_paid_broadcast=allow_paid_broadcast,
                message_effect_id=message_effect_id,
                suggested_post_parameters=suggested_post_parameters,
                reply_parameters=reply_parameters,
                reply_markup=reply_markup,
            ),
        )
        return Message.model_validate(response)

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
        response = await self.call_api(
            "createInvoiceLink",
            **_exclude_none(
                business_connection_id=business_connection_id,
                title=title,
                description=description,
                payload=payload,
                provider_token=provider_token,
                currency=currency,
                prices=prices,
                subscription_period=subscription_period,
                max_tip_amount=max_tip_amount,
                suggested_tip_amounts=suggested_tip_amounts,
                provider_data=provider_data,
                photo_url=photo_url,
                photo_size=photo_size,
                photo_width=photo_width,
                photo_height=photo_height,
                need_name=need_name,
                need_phone_number=need_phone_number,
                need_email=need_email,
                need_shipping_address=need_shipping_address,
                send_phone_number_to_provider=send_phone_number_to_provider,
                send_email_to_provider=send_email_to_provider,
                is_flexible=is_flexible,
            ),
        )
        return _type_adapter(str).validate_python(response)

    async def answer_shipping_query(
        self,
        *,
        shipping_query_id: str,
        ok: bool,
        shipping_options: list[ShippingOption] | None = None,
        error_message: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#answershippingquery"""
        response = await self.call_api(
            "answerShippingQuery",
            **_exclude_none(
                shipping_query_id=shipping_query_id,
                ok=ok,
                shipping_options=shipping_options,
                error_message=error_message,
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def answer_pre_checkout_query(
        self,
        *,
        pre_checkout_query_id: str,
        ok: bool,
        error_message: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#answerprecheckoutquery"""
        response = await self.call_api(
            "answerPreCheckoutQuery",
            **_exclude_none(
                pre_checkout_query_id=pre_checkout_query_id,
                ok=ok,
                error_message=error_message,
            ),
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def get_my_star_balance(self) -> StarAmount:
        """https://core.telegram.org/bots/api#getmystarbalance"""
        response = await self.call_api("getMyStarBalance")
        return StarAmount.model_validate(response)

    async def get_star_transactions(
        self,
        *,
        offset: int | None = None,
        limit: int | None = None,
    ) -> StarTransactions:
        """https://core.telegram.org/bots/api#getstartransactions"""
        response = await self.call_api(
            "getStarTransactions", **_exclude_none(offset=offset, limit=limit)
        )
        return StarTransactions.model_validate(response)

    async def refund_star_payment(
        self,
        *,
        user_id: int,
        telegram_payment_charge_id: str,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#refundstarpayment"""
        response = await self.call_api(
            "refundStarPayment",
            user_id=user_id,
            telegram_payment_charge_id=telegram_payment_charge_id,
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def edit_user_star_subscription(
        self,
        *,
        user_id: int,
        telegram_payment_charge_id: str,
        is_canceled: bool,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#edituserstarsubscription"""
        response = await self.call_api(
            "editUserStarSubscription",
            user_id=user_id,
            telegram_payment_charge_id=telegram_payment_charge_id,
            is_canceled=is_canceled,
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_passport_data_errors(
        self,
        *,
        user_id: int,
        errors: list[PassportElementError],
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setpassportdataerrors"""
        response = await self.call_api(
            "setPassportDataErrors", user_id=user_id, errors=errors
        )
        return _type_adapter(Literal[True]).validate_python(response)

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
        response = await self.call_api(
            "sendGame",
            **_exclude_none(
                business_connection_id=business_connection_id,
                chat_id=chat_id,
                message_thread_id=message_thread_id,
                game_short_name=game_short_name,
                disable_notification=disable_notification,
                protect_content=protect_content,
                allow_paid_broadcast=allow_paid_broadcast,
                message_effect_id=message_effect_id,
                reply_parameters=reply_parameters,
                reply_markup=reply_markup,
            ),
        )
        return Message.model_validate(response)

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
        response = await self.call_api(
            "setGameScore",
            **_exclude_none(
                user_id=user_id,
                score=score,
                force=force,
                disable_edit_message=disable_edit_message,
                chat_id=chat_id,
                message_id=message_id,
                inline_message_id=inline_message_id,
            ),
        )
        return _type_adapter(Message | Literal[True]).validate_python(response)

    async def get_game_high_scores(
        self,
        *,
        user_id: int,
        chat_id: int | None = None,
        message_id: int | None = None,
        inline_message_id: str | None = None,
    ) -> list[GameHighScore]:
        """https://core.telegram.org/bots/api#getgamehighscores"""
        response = await self.call_api(
            "getGameHighScores",
            **_exclude_none(
                user_id=user_id,
                chat_id=chat_id,
                message_id=message_id,
                inline_message_id=inline_message_id,
            ),
        )
        return _type_adapter(list[GameHighScore]).validate_python(response)
