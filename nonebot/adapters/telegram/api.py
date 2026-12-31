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
        params: dict[str, object] = {}
        if offset is not None:
            params["offset"] = offset
        if limit is not None:
            params["limit"] = limit
        if timeout is not None:
            params["timeout"] = timeout
        if allowed_updates is not None:
            params["allowed_updates"] = allowed_updates
        response = await self.call_api("getUpdates", **params)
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
        params: dict[str, object] = {"url": url}
        if certificate is not None:
            params["certificate"] = certificate
        if ip_address is not None:
            params["ip_address"] = ip_address
        if max_connections is not None:
            params["max_connections"] = max_connections
        if allowed_updates is not None:
            params["allowed_updates"] = allowed_updates
        if drop_pending_updates is not None:
            params["drop_pending_updates"] = drop_pending_updates
        if secret_token is not None:
            params["secret_token"] = secret_token
        response = await self.call_api("setWebhook", **params)
        return _type_adapter(Literal[True]).validate_python(response)

    async def delete_webhook(
        self,
        *,
        drop_pending_updates: bool | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deletewebhook"""
        params: dict[str, object] = {}
        if drop_pending_updates is not None:
            params["drop_pending_updates"] = drop_pending_updates
        response = await self.call_api("deleteWebhook", **params)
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
        params: dict[str, object] = {"text": text}
        if business_connection_id is not None:
            params["business_connection_id"] = business_connection_id
        if chat_id is not None:
            params["chat_id"] = chat_id
        if message_thread_id is not None:
            params["message_thread_id"] = message_thread_id
        if direct_messages_topic_id is not None:
            params["direct_messages_topic_id"] = direct_messages_topic_id
        if ephemeral_message_parameters is not None:
            params["ephemeral_message_parameters"] = ephemeral_message_parameters
        if parse_mode is not None:
            params["parse_mode"] = parse_mode
        if entities is not None:
            params["entities"] = entities
        if link_preview_options is not None:
            params["link_preview_options"] = link_preview_options
        if disable_notification is not None:
            params["disable_notification"] = disable_notification
        if protect_content is not None:
            params["protect_content"] = protect_content
        if allow_paid_broadcast is not None:
            params["allow_paid_broadcast"] = allow_paid_broadcast
        if message_effect_id is not None:
            params["message_effect_id"] = message_effect_id
        if suggested_post_parameters is not None:
            params["suggested_post_parameters"] = suggested_post_parameters
        if reply_parameters is not None:
            params["reply_parameters"] = reply_parameters
        if reply_markup is not None:
            params["reply_markup"] = reply_markup
        response = await self.call_api("sendMessage", **params)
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
        params: dict[str, object] = {
            "chat_id": chat_id,
            "from_chat_id": from_chat_id,
            "message_id": message_id,
        }
        if message_thread_id is not None:
            params["message_thread_id"] = message_thread_id
        if direct_messages_topic_id is not None:
            params["direct_messages_topic_id"] = direct_messages_topic_id
        if video_start_timestamp is not None:
            params["video_start_timestamp"] = video_start_timestamp
        if disable_notification is not None:
            params["disable_notification"] = disable_notification
        if protect_content is not None:
            params["protect_content"] = protect_content
        if message_effect_id is not None:
            params["message_effect_id"] = message_effect_id
        if suggested_post_parameters is not None:
            params["suggested_post_parameters"] = suggested_post_parameters
        response = await self.call_api("forwardMessage", **params)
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
        params: dict[str, object] = {
            "chat_id": chat_id,
            "from_chat_id": from_chat_id,
            "message_ids": message_ids,
        }
        if message_thread_id is not None:
            params["message_thread_id"] = message_thread_id
        if direct_messages_topic_id is not None:
            params["direct_messages_topic_id"] = direct_messages_topic_id
        if disable_notification is not None:
            params["disable_notification"] = disable_notification
        if protect_content is not None:
            params["protect_content"] = protect_content
        response = await self.call_api("forwardMessages", **params)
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
        params: dict[str, object] = {
            "chat_id": chat_id,
            "from_chat_id": from_chat_id,
            "message_id": message_id,
        }
        if message_thread_id is not None:
            params["message_thread_id"] = message_thread_id
        if direct_messages_topic_id is not None:
            params["direct_messages_topic_id"] = direct_messages_topic_id
        if video_start_timestamp is not None:
            params["video_start_timestamp"] = video_start_timestamp
        if caption is not None:
            params["caption"] = caption
        if parse_mode is not None:
            params["parse_mode"] = parse_mode
        if caption_entities is not None:
            params["caption_entities"] = caption_entities
        if show_caption_above_media is not None:
            params["show_caption_above_media"] = show_caption_above_media
        if disable_notification is not None:
            params["disable_notification"] = disable_notification
        if protect_content is not None:
            params["protect_content"] = protect_content
        if allow_paid_broadcast is not None:
            params["allow_paid_broadcast"] = allow_paid_broadcast
        if message_effect_id is not None:
            params["message_effect_id"] = message_effect_id
        if suggested_post_parameters is not None:
            params["suggested_post_parameters"] = suggested_post_parameters
        if reply_parameters is not None:
            params["reply_parameters"] = reply_parameters
        if reply_markup is not None:
            params["reply_markup"] = reply_markup
        response = await self.call_api("copyMessage", **params)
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
        params: dict[str, object] = {
            "chat_id": chat_id,
            "from_chat_id": from_chat_id,
            "message_ids": message_ids,
        }
        if message_thread_id is not None:
            params["message_thread_id"] = message_thread_id
        if direct_messages_topic_id is not None:
            params["direct_messages_topic_id"] = direct_messages_topic_id
        if disable_notification is not None:
            params["disable_notification"] = disable_notification
        if protect_content is not None:
            params["protect_content"] = protect_content
        if remove_caption is not None:
            params["remove_caption"] = remove_caption
        response = await self.call_api("copyMessages", **params)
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
        params: dict[str, object] = {"photo": photo}
        if business_connection_id is not None:
            params["business_connection_id"] = business_connection_id
        if chat_id is not None:
            params["chat_id"] = chat_id
        if message_thread_id is not None:
            params["message_thread_id"] = message_thread_id
        if direct_messages_topic_id is not None:
            params["direct_messages_topic_id"] = direct_messages_topic_id
        if ephemeral_message_parameters is not None:
            params["ephemeral_message_parameters"] = ephemeral_message_parameters
        if caption is not None:
            params["caption"] = caption
        if parse_mode is not None:
            params["parse_mode"] = parse_mode
        if caption_entities is not None:
            params["caption_entities"] = caption_entities
        if show_caption_above_media is not None:
            params["show_caption_above_media"] = show_caption_above_media
        if has_spoiler is not None:
            params["has_spoiler"] = has_spoiler
        if disable_notification is not None:
            params["disable_notification"] = disable_notification
        if protect_content is not None:
            params["protect_content"] = protect_content
        if allow_paid_broadcast is not None:
            params["allow_paid_broadcast"] = allow_paid_broadcast
        if message_effect_id is not None:
            params["message_effect_id"] = message_effect_id
        if suggested_post_parameters is not None:
            params["suggested_post_parameters"] = suggested_post_parameters
        if reply_parameters is not None:
            params["reply_parameters"] = reply_parameters
        if reply_markup is not None:
            params["reply_markup"] = reply_markup
        response = await self.call_api("sendPhoto", **params)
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
        params: dict[str, object] = {"live_photo": live_photo, "photo": photo}
        if business_connection_id is not None:
            params["business_connection_id"] = business_connection_id
        if chat_id is not None:
            params["chat_id"] = chat_id
        if message_thread_id is not None:
            params["message_thread_id"] = message_thread_id
        if direct_messages_topic_id is not None:
            params["direct_messages_topic_id"] = direct_messages_topic_id
        if ephemeral_message_parameters is not None:
            params["ephemeral_message_parameters"] = ephemeral_message_parameters
        if caption is not None:
            params["caption"] = caption
        if parse_mode is not None:
            params["parse_mode"] = parse_mode
        if caption_entities is not None:
            params["caption_entities"] = caption_entities
        if show_caption_above_media is not None:
            params["show_caption_above_media"] = show_caption_above_media
        if has_spoiler is not None:
            params["has_spoiler"] = has_spoiler
        if disable_notification is not None:
            params["disable_notification"] = disable_notification
        if protect_content is not None:
            params["protect_content"] = protect_content
        if allow_paid_broadcast is not None:
            params["allow_paid_broadcast"] = allow_paid_broadcast
        if message_effect_id is not None:
            params["message_effect_id"] = message_effect_id
        if suggested_post_parameters is not None:
            params["suggested_post_parameters"] = suggested_post_parameters
        if reply_parameters is not None:
            params["reply_parameters"] = reply_parameters
        if reply_markup is not None:
            params["reply_markup"] = reply_markup
        response = await self.call_api("sendLivePhoto", **params)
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
        params: dict[str, object] = {"audio": audio}
        if business_connection_id is not None:
            params["business_connection_id"] = business_connection_id
        if chat_id is not None:
            params["chat_id"] = chat_id
        if message_thread_id is not None:
            params["message_thread_id"] = message_thread_id
        if direct_messages_topic_id is not None:
            params["direct_messages_topic_id"] = direct_messages_topic_id
        if ephemeral_message_parameters is not None:
            params["ephemeral_message_parameters"] = ephemeral_message_parameters
        if caption is not None:
            params["caption"] = caption
        if parse_mode is not None:
            params["parse_mode"] = parse_mode
        if caption_entities is not None:
            params["caption_entities"] = caption_entities
        if duration is not None:
            params["duration"] = duration
        if performer is not None:
            params["performer"] = performer
        if title is not None:
            params["title"] = title
        if thumbnail is not None:
            params["thumbnail"] = thumbnail
        if disable_notification is not None:
            params["disable_notification"] = disable_notification
        if protect_content is not None:
            params["protect_content"] = protect_content
        if allow_paid_broadcast is not None:
            params["allow_paid_broadcast"] = allow_paid_broadcast
        if message_effect_id is not None:
            params["message_effect_id"] = message_effect_id
        if suggested_post_parameters is not None:
            params["suggested_post_parameters"] = suggested_post_parameters
        if reply_parameters is not None:
            params["reply_parameters"] = reply_parameters
        if reply_markup is not None:
            params["reply_markup"] = reply_markup
        response = await self.call_api("sendAudio", **params)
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
        params: dict[str, object] = {"document": document}
        if business_connection_id is not None:
            params["business_connection_id"] = business_connection_id
        if chat_id is not None:
            params["chat_id"] = chat_id
        if message_thread_id is not None:
            params["message_thread_id"] = message_thread_id
        if direct_messages_topic_id is not None:
            params["direct_messages_topic_id"] = direct_messages_topic_id
        if ephemeral_message_parameters is not None:
            params["ephemeral_message_parameters"] = ephemeral_message_parameters
        if thumbnail is not None:
            params["thumbnail"] = thumbnail
        if caption is not None:
            params["caption"] = caption
        if parse_mode is not None:
            params["parse_mode"] = parse_mode
        if caption_entities is not None:
            params["caption_entities"] = caption_entities
        if disable_content_type_detection is not None:
            params["disable_content_type_detection"] = disable_content_type_detection
        if disable_notification is not None:
            params["disable_notification"] = disable_notification
        if protect_content is not None:
            params["protect_content"] = protect_content
        if allow_paid_broadcast is not None:
            params["allow_paid_broadcast"] = allow_paid_broadcast
        if message_effect_id is not None:
            params["message_effect_id"] = message_effect_id
        if suggested_post_parameters is not None:
            params["suggested_post_parameters"] = suggested_post_parameters
        if reply_parameters is not None:
            params["reply_parameters"] = reply_parameters
        if reply_markup is not None:
            params["reply_markup"] = reply_markup
        response = await self.call_api("sendDocument", **params)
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
        params: dict[str, object] = {"video": video}
        if business_connection_id is not None:
            params["business_connection_id"] = business_connection_id
        if chat_id is not None:
            params["chat_id"] = chat_id
        if message_thread_id is not None:
            params["message_thread_id"] = message_thread_id
        if direct_messages_topic_id is not None:
            params["direct_messages_topic_id"] = direct_messages_topic_id
        if ephemeral_message_parameters is not None:
            params["ephemeral_message_parameters"] = ephemeral_message_parameters
        if duration is not None:
            params["duration"] = duration
        if width is not None:
            params["width"] = width
        if height is not None:
            params["height"] = height
        if thumbnail is not None:
            params["thumbnail"] = thumbnail
        if cover is not None:
            params["cover"] = cover
        if start_timestamp is not None:
            params["start_timestamp"] = start_timestamp
        if caption is not None:
            params["caption"] = caption
        if parse_mode is not None:
            params["parse_mode"] = parse_mode
        if caption_entities is not None:
            params["caption_entities"] = caption_entities
        if show_caption_above_media is not None:
            params["show_caption_above_media"] = show_caption_above_media
        if has_spoiler is not None:
            params["has_spoiler"] = has_spoiler
        if supports_streaming is not None:
            params["supports_streaming"] = supports_streaming
        if disable_notification is not None:
            params["disable_notification"] = disable_notification
        if protect_content is not None:
            params["protect_content"] = protect_content
        if allow_paid_broadcast is not None:
            params["allow_paid_broadcast"] = allow_paid_broadcast
        if message_effect_id is not None:
            params["message_effect_id"] = message_effect_id
        if suggested_post_parameters is not None:
            params["suggested_post_parameters"] = suggested_post_parameters
        if reply_parameters is not None:
            params["reply_parameters"] = reply_parameters
        if reply_markup is not None:
            params["reply_markup"] = reply_markup
        response = await self.call_api("sendVideo", **params)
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
        params: dict[str, object] = {"animation": animation}
        if business_connection_id is not None:
            params["business_connection_id"] = business_connection_id
        if chat_id is not None:
            params["chat_id"] = chat_id
        if message_thread_id is not None:
            params["message_thread_id"] = message_thread_id
        if direct_messages_topic_id is not None:
            params["direct_messages_topic_id"] = direct_messages_topic_id
        if ephemeral_message_parameters is not None:
            params["ephemeral_message_parameters"] = ephemeral_message_parameters
        if duration is not None:
            params["duration"] = duration
        if width is not None:
            params["width"] = width
        if height is not None:
            params["height"] = height
        if thumbnail is not None:
            params["thumbnail"] = thumbnail
        if caption is not None:
            params["caption"] = caption
        if parse_mode is not None:
            params["parse_mode"] = parse_mode
        if caption_entities is not None:
            params["caption_entities"] = caption_entities
        if show_caption_above_media is not None:
            params["show_caption_above_media"] = show_caption_above_media
        if has_spoiler is not None:
            params["has_spoiler"] = has_spoiler
        if disable_notification is not None:
            params["disable_notification"] = disable_notification
        if protect_content is not None:
            params["protect_content"] = protect_content
        if allow_paid_broadcast is not None:
            params["allow_paid_broadcast"] = allow_paid_broadcast
        if message_effect_id is not None:
            params["message_effect_id"] = message_effect_id
        if suggested_post_parameters is not None:
            params["suggested_post_parameters"] = suggested_post_parameters
        if reply_parameters is not None:
            params["reply_parameters"] = reply_parameters
        if reply_markup is not None:
            params["reply_markup"] = reply_markup
        response = await self.call_api("sendAnimation", **params)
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
        params: dict[str, object] = {"voice": voice}
        if business_connection_id is not None:
            params["business_connection_id"] = business_connection_id
        if chat_id is not None:
            params["chat_id"] = chat_id
        if message_thread_id is not None:
            params["message_thread_id"] = message_thread_id
        if direct_messages_topic_id is not None:
            params["direct_messages_topic_id"] = direct_messages_topic_id
        if ephemeral_message_parameters is not None:
            params["ephemeral_message_parameters"] = ephemeral_message_parameters
        if caption is not None:
            params["caption"] = caption
        if parse_mode is not None:
            params["parse_mode"] = parse_mode
        if caption_entities is not None:
            params["caption_entities"] = caption_entities
        if duration is not None:
            params["duration"] = duration
        if disable_notification is not None:
            params["disable_notification"] = disable_notification
        if protect_content is not None:
            params["protect_content"] = protect_content
        if allow_paid_broadcast is not None:
            params["allow_paid_broadcast"] = allow_paid_broadcast
        if message_effect_id is not None:
            params["message_effect_id"] = message_effect_id
        if suggested_post_parameters is not None:
            params["suggested_post_parameters"] = suggested_post_parameters
        if reply_parameters is not None:
            params["reply_parameters"] = reply_parameters
        if reply_markup is not None:
            params["reply_markup"] = reply_markup
        response = await self.call_api("sendVoice", **params)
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
        params: dict[str, object] = {"video_note": video_note}
        if business_connection_id is not None:
            params["business_connection_id"] = business_connection_id
        if chat_id is not None:
            params["chat_id"] = chat_id
        if message_thread_id is not None:
            params["message_thread_id"] = message_thread_id
        if direct_messages_topic_id is not None:
            params["direct_messages_topic_id"] = direct_messages_topic_id
        if ephemeral_message_parameters is not None:
            params["ephemeral_message_parameters"] = ephemeral_message_parameters
        if duration is not None:
            params["duration"] = duration
        if length is not None:
            params["length"] = length
        if thumbnail is not None:
            params["thumbnail"] = thumbnail
        if disable_notification is not None:
            params["disable_notification"] = disable_notification
        if protect_content is not None:
            params["protect_content"] = protect_content
        if allow_paid_broadcast is not None:
            params["allow_paid_broadcast"] = allow_paid_broadcast
        if message_effect_id is not None:
            params["message_effect_id"] = message_effect_id
        if suggested_post_parameters is not None:
            params["suggested_post_parameters"] = suggested_post_parameters
        if reply_parameters is not None:
            params["reply_parameters"] = reply_parameters
        if reply_markup is not None:
            params["reply_markup"] = reply_markup
        response = await self.call_api("sendVideoNote", **params)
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
        params: dict[str, object] = {"chat_id": chat_id, "html": html}
        if message_thread_id is not None:
            params["message_thread_id"] = message_thread_id
        if width is not None:
            params["width"] = width
        if height is not None:
            params["height"] = height
        if public_data is not None:
            params["public_data"] = public_data
        if chat_data is not None:
            params["chat_data"] = chat_data
        if caption is not None:
            params["caption"] = caption
        if parse_mode is not None:
            params["parse_mode"] = parse_mode
        if caption_entities is not None:
            params["caption_entities"] = caption_entities
        if show_caption_above_media is not None:
            params["show_caption_above_media"] = show_caption_above_media
        if allow_queries is not None:
            params["allow_queries"] = allow_queries
        if is_shared is not None:
            params["is_shared"] = is_shared
        if disable_notification is not None:
            params["disable_notification"] = disable_notification
        if protect_content is not None:
            params["protect_content"] = protect_content
        if allow_paid_broadcast is not None:
            params["allow_paid_broadcast"] = allow_paid_broadcast
        if message_effect_id is not None:
            params["message_effect_id"] = message_effect_id
        if reply_parameters is not None:
            params["reply_parameters"] = reply_parameters
        if reply_markup is not None:
            params["reply_markup"] = reply_markup
        response = await self.call_api("sendWidget", **params)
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
        params: dict[str, object] = {"chat_id": chat_id, "widget_id": widget_id}
        if message_thread_id is not None:
            params["message_thread_id"] = message_thread_id
        if chat_data is not None:
            params["chat_data"] = chat_data
        if caption is not None:
            params["caption"] = caption
        if parse_mode is not None:
            params["parse_mode"] = parse_mode
        if caption_entities is not None:
            params["caption_entities"] = caption_entities
        if show_caption_above_media is not None:
            params["show_caption_above_media"] = show_caption_above_media
        if disable_notification is not None:
            params["disable_notification"] = disable_notification
        if protect_content is not None:
            params["protect_content"] = protect_content
        if allow_paid_broadcast is not None:
            params["allow_paid_broadcast"] = allow_paid_broadcast
        if message_effect_id is not None:
            params["message_effect_id"] = message_effect_id
        if reply_parameters is not None:
            params["reply_parameters"] = reply_parameters
        if reply_markup is not None:
            params["reply_markup"] = reply_markup
        response = await self.call_api("sendSharedWidget", **params)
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
        params: dict[str, object] = {
            "chat_id": chat_id,
            "star_count": star_count,
            "media": media,
        }
        if business_connection_id is not None:
            params["business_connection_id"] = business_connection_id
        if message_thread_id is not None:
            params["message_thread_id"] = message_thread_id
        if direct_messages_topic_id is not None:
            params["direct_messages_topic_id"] = direct_messages_topic_id
        if payload is not None:
            params["payload"] = payload
        if caption is not None:
            params["caption"] = caption
        if parse_mode is not None:
            params["parse_mode"] = parse_mode
        if caption_entities is not None:
            params["caption_entities"] = caption_entities
        if show_caption_above_media is not None:
            params["show_caption_above_media"] = show_caption_above_media
        if disable_notification is not None:
            params["disable_notification"] = disable_notification
        if protect_content is not None:
            params["protect_content"] = protect_content
        if allow_paid_broadcast is not None:
            params["allow_paid_broadcast"] = allow_paid_broadcast
        if suggested_post_parameters is not None:
            params["suggested_post_parameters"] = suggested_post_parameters
        if reply_parameters is not None:
            params["reply_parameters"] = reply_parameters
        if reply_markup is not None:
            params["reply_markup"] = reply_markup
        response = await self.call_api("sendPaidMedia", **params)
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
        params: dict[str, object] = {"chat_id": chat_id, "media": media}
        if business_connection_id is not None:
            params["business_connection_id"] = business_connection_id
        if message_thread_id is not None:
            params["message_thread_id"] = message_thread_id
        if direct_messages_topic_id is not None:
            params["direct_messages_topic_id"] = direct_messages_topic_id
        if disable_notification is not None:
            params["disable_notification"] = disable_notification
        if protect_content is not None:
            params["protect_content"] = protect_content
        if allow_paid_broadcast is not None:
            params["allow_paid_broadcast"] = allow_paid_broadcast
        if message_effect_id is not None:
            params["message_effect_id"] = message_effect_id
        if reply_parameters is not None:
            params["reply_parameters"] = reply_parameters
        response = await self.call_api("sendMediaGroup", **params)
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
        params: dict[str, object] = {"latitude": latitude, "longitude": longitude}
        if business_connection_id is not None:
            params["business_connection_id"] = business_connection_id
        if chat_id is not None:
            params["chat_id"] = chat_id
        if message_thread_id is not None:
            params["message_thread_id"] = message_thread_id
        if direct_messages_topic_id is not None:
            params["direct_messages_topic_id"] = direct_messages_topic_id
        if ephemeral_message_parameters is not None:
            params["ephemeral_message_parameters"] = ephemeral_message_parameters
        if horizontal_accuracy is not None:
            params["horizontal_accuracy"] = horizontal_accuracy
        if live_period is not None:
            params["live_period"] = live_period
        if heading is not None:
            params["heading"] = heading
        if proximity_alert_radius is not None:
            params["proximity_alert_radius"] = proximity_alert_radius
        if disable_notification is not None:
            params["disable_notification"] = disable_notification
        if protect_content is not None:
            params["protect_content"] = protect_content
        if allow_paid_broadcast is not None:
            params["allow_paid_broadcast"] = allow_paid_broadcast
        if message_effect_id is not None:
            params["message_effect_id"] = message_effect_id
        if suggested_post_parameters is not None:
            params["suggested_post_parameters"] = suggested_post_parameters
        if reply_parameters is not None:
            params["reply_parameters"] = reply_parameters
        if reply_markup is not None:
            params["reply_markup"] = reply_markup
        response = await self.call_api("sendLocation", **params)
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
        params: dict[str, object] = {
            "latitude": latitude,
            "longitude": longitude,
            "title": title,
            "address": address,
        }
        if business_connection_id is not None:
            params["business_connection_id"] = business_connection_id
        if chat_id is not None:
            params["chat_id"] = chat_id
        if message_thread_id is not None:
            params["message_thread_id"] = message_thread_id
        if direct_messages_topic_id is not None:
            params["direct_messages_topic_id"] = direct_messages_topic_id
        if ephemeral_message_parameters is not None:
            params["ephemeral_message_parameters"] = ephemeral_message_parameters
        if foursquare_id is not None:
            params["foursquare_id"] = foursquare_id
        if foursquare_type is not None:
            params["foursquare_type"] = foursquare_type
        if google_place_id is not None:
            params["google_place_id"] = google_place_id
        if google_place_type is not None:
            params["google_place_type"] = google_place_type
        if disable_notification is not None:
            params["disable_notification"] = disable_notification
        if protect_content is not None:
            params["protect_content"] = protect_content
        if allow_paid_broadcast is not None:
            params["allow_paid_broadcast"] = allow_paid_broadcast
        if message_effect_id is not None:
            params["message_effect_id"] = message_effect_id
        if suggested_post_parameters is not None:
            params["suggested_post_parameters"] = suggested_post_parameters
        if reply_parameters is not None:
            params["reply_parameters"] = reply_parameters
        if reply_markup is not None:
            params["reply_markup"] = reply_markup
        response = await self.call_api("sendVenue", **params)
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
        params: dict[str, object] = {
            "phone_number": phone_number,
            "first_name": first_name,
        }
        if business_connection_id is not None:
            params["business_connection_id"] = business_connection_id
        if chat_id is not None:
            params["chat_id"] = chat_id
        if message_thread_id is not None:
            params["message_thread_id"] = message_thread_id
        if direct_messages_topic_id is not None:
            params["direct_messages_topic_id"] = direct_messages_topic_id
        if ephemeral_message_parameters is not None:
            params["ephemeral_message_parameters"] = ephemeral_message_parameters
        if last_name is not None:
            params["last_name"] = last_name
        if vcard is not None:
            params["vcard"] = vcard
        if disable_notification is not None:
            params["disable_notification"] = disable_notification
        if protect_content is not None:
            params["protect_content"] = protect_content
        if allow_paid_broadcast is not None:
            params["allow_paid_broadcast"] = allow_paid_broadcast
        if message_effect_id is not None:
            params["message_effect_id"] = message_effect_id
        if suggested_post_parameters is not None:
            params["suggested_post_parameters"] = suggested_post_parameters
        if reply_parameters is not None:
            params["reply_parameters"] = reply_parameters
        if reply_markup is not None:
            params["reply_markup"] = reply_markup
        response = await self.call_api("sendContact", **params)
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
        params: dict[str, object] = {
            "chat_id": chat_id,
            "question": question,
            "options": options,
        }
        if business_connection_id is not None:
            params["business_connection_id"] = business_connection_id
        if message_thread_id is not None:
            params["message_thread_id"] = message_thread_id
        if question_parse_mode is not None:
            params["question_parse_mode"] = question_parse_mode
        if question_entities is not None:
            params["question_entities"] = question_entities
        if is_anonymous is not None:
            params["is_anonymous"] = is_anonymous
        if type is not None:
            params["type"] = type
        if allows_multiple_answers is not None:
            params["allows_multiple_answers"] = allows_multiple_answers
        if allows_revoting is not None:
            params["allows_revoting"] = allows_revoting
        if shuffle_options is not None:
            params["shuffle_options"] = shuffle_options
        if allow_adding_options is not None:
            params["allow_adding_options"] = allow_adding_options
        if hide_results_until_closes is not None:
            params["hide_results_until_closes"] = hide_results_until_closes
        if members_only is not None:
            params["members_only"] = members_only
        if country_codes is not None:
            params["country_codes"] = country_codes
        if correct_option_ids is not None:
            params["correct_option_ids"] = correct_option_ids
        if explanation is not None:
            params["explanation"] = explanation
        if explanation_parse_mode is not None:
            params["explanation_parse_mode"] = explanation_parse_mode
        if explanation_entities is not None:
            params["explanation_entities"] = explanation_entities
        if explanation_media is not None:
            params["explanation_media"] = explanation_media
        if open_period is not None:
            params["open_period"] = open_period
        if close_date is not None:
            params["close_date"] = close_date
        if is_closed is not None:
            params["is_closed"] = is_closed
        if description is not None:
            params["description"] = description
        if description_parse_mode is not None:
            params["description_parse_mode"] = description_parse_mode
        if description_entities is not None:
            params["description_entities"] = description_entities
        if media is not None:
            params["media"] = media
        if disable_notification is not None:
            params["disable_notification"] = disable_notification
        if protect_content is not None:
            params["protect_content"] = protect_content
        if allow_paid_broadcast is not None:
            params["allow_paid_broadcast"] = allow_paid_broadcast
        if message_effect_id is not None:
            params["message_effect_id"] = message_effect_id
        if reply_parameters is not None:
            params["reply_parameters"] = reply_parameters
        if reply_markup is not None:
            params["reply_markup"] = reply_markup
        response = await self.call_api("sendPoll", **params)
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
        params: dict[str, object] = {
            "business_connection_id": business_connection_id,
            "chat_id": chat_id,
            "checklist": checklist,
        }
        if disable_notification is not None:
            params["disable_notification"] = disable_notification
        if protect_content is not None:
            params["protect_content"] = protect_content
        if message_effect_id is not None:
            params["message_effect_id"] = message_effect_id
        if reply_parameters is not None:
            params["reply_parameters"] = reply_parameters
        if reply_markup is not None:
            params["reply_markup"] = reply_markup
        response = await self.call_api("sendChecklist", **params)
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
        params: dict[str, object] = {"chat_id": chat_id}
        if business_connection_id is not None:
            params["business_connection_id"] = business_connection_id
        if message_thread_id is not None:
            params["message_thread_id"] = message_thread_id
        if direct_messages_topic_id is not None:
            params["direct_messages_topic_id"] = direct_messages_topic_id
        if emoji is not None:
            params["emoji"] = emoji
        if disable_notification is not None:
            params["disable_notification"] = disable_notification
        if protect_content is not None:
            params["protect_content"] = protect_content
        if allow_paid_broadcast is not None:
            params["allow_paid_broadcast"] = allow_paid_broadcast
        if message_effect_id is not None:
            params["message_effect_id"] = message_effect_id
        if suggested_post_parameters is not None:
            params["suggested_post_parameters"] = suggested_post_parameters
        if reply_parameters is not None:
            params["reply_parameters"] = reply_parameters
        if reply_markup is not None:
            params["reply_markup"] = reply_markup
        response = await self.call_api("sendDice", **params)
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
        params: dict[str, object] = {"chat_id": chat_id, "draft_id": draft_id}
        if message_thread_id is not None:
            params["message_thread_id"] = message_thread_id
        if text is not None:
            params["text"] = text
        if parse_mode is not None:
            params["parse_mode"] = parse_mode
        if entities is not None:
            params["entities"] = entities
        if can_stop is not None:
            params["can_stop"] = can_stop
        if keep_on_stop is not None:
            params["keep_on_stop"] = keep_on_stop
        response = await self.call_api("sendMessageDraft", **params)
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
        params: dict[str, object] = {"chat_id": chat_id, "action": action}
        if business_connection_id is not None:
            params["business_connection_id"] = business_connection_id
        if message_thread_id is not None:
            params["message_thread_id"] = message_thread_id
        response = await self.call_api("sendChatAction", **params)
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
        params: dict[str, object] = {"chat_id": chat_id, "message_id": message_id}
        if reaction is not None:
            params["reaction"] = reaction
        if is_big is not None:
            params["is_big"] = is_big
        response = await self.call_api("setMessageReaction", **params)
        return _type_adapter(Literal[True]).validate_python(response)

    async def get_user_profile_photos(
        self,
        *,
        user_id: int,
        offset: int | None = None,
        limit: int | None = None,
    ) -> UserProfilePhotos:
        """https://core.telegram.org/bots/api#getuserprofilephotos"""
        params: dict[str, object] = {"user_id": user_id}
        if offset is not None:
            params["offset"] = offset
        if limit is not None:
            params["limit"] = limit
        response = await self.call_api("getUserProfilePhotos", **params)
        return UserProfilePhotos.model_validate(response)

    async def get_user_profile_audios(
        self,
        *,
        user_id: int,
        offset: int | None = None,
        limit: int | None = None,
    ) -> UserProfileAudios:
        """https://core.telegram.org/bots/api#getuserprofileaudios"""
        params: dict[str, object] = {"user_id": user_id}
        if offset is not None:
            params["offset"] = offset
        if limit is not None:
            params["limit"] = limit
        response = await self.call_api("getUserProfileAudios", **params)
        return UserProfileAudios.model_validate(response)

    async def set_user_emoji_status(
        self,
        *,
        user_id: int,
        emoji_status_custom_emoji_id: str | None = None,
        emoji_status_expiration_date: int | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setuseremojistatus"""
        params: dict[str, object] = {"user_id": user_id}
        if emoji_status_custom_emoji_id is not None:
            params["emoji_status_custom_emoji_id"] = emoji_status_custom_emoji_id
        if emoji_status_expiration_date is not None:
            params["emoji_status_expiration_date"] = emoji_status_expiration_date
        response = await self.call_api("setUserEmojiStatus", **params)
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
        params: dict[str, object] = {"chat_id": chat_id, "user_id": user_id}
        if until_date is not None:
            params["until_date"] = until_date
        if revoke_messages is not None:
            params["revoke_messages"] = revoke_messages
        response = await self.call_api("banChatMember", **params)
        return _type_adapter(Literal[True]).validate_python(response)

    async def unban_chat_member(
        self,
        *,
        chat_id: int | str,
        user_id: int,
        only_if_banned: bool | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#unbanchatmember"""
        params: dict[str, object] = {"chat_id": chat_id, "user_id": user_id}
        if only_if_banned is not None:
            params["only_if_banned"] = only_if_banned
        response = await self.call_api("unbanChatMember", **params)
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
        params: dict[str, object] = {
            "chat_id": chat_id,
            "user_id": user_id,
            "permissions": permissions,
        }
        if use_independent_chat_permissions is not None:
            params["use_independent_chat_permissions"] = (
                use_independent_chat_permissions
            )
        if until_date is not None:
            params["until_date"] = until_date
        response = await self.call_api("restrictChatMember", **params)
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
        params: dict[str, object] = {"chat_id": chat_id, "user_id": user_id}
        if is_anonymous is not None:
            params["is_anonymous"] = is_anonymous
        if can_manage_chat is not None:
            params["can_manage_chat"] = can_manage_chat
        if can_delete_messages is not None:
            params["can_delete_messages"] = can_delete_messages
        if can_manage_video_chats is not None:
            params["can_manage_video_chats"] = can_manage_video_chats
        if can_restrict_members is not None:
            params["can_restrict_members"] = can_restrict_members
        if can_promote_members is not None:
            params["can_promote_members"] = can_promote_members
        if can_change_info is not None:
            params["can_change_info"] = can_change_info
        if can_invite_users is not None:
            params["can_invite_users"] = can_invite_users
        if can_post_stories is not None:
            params["can_post_stories"] = can_post_stories
        if can_edit_stories is not None:
            params["can_edit_stories"] = can_edit_stories
        if can_delete_stories is not None:
            params["can_delete_stories"] = can_delete_stories
        if can_post_messages is not None:
            params["can_post_messages"] = can_post_messages
        if can_edit_messages is not None:
            params["can_edit_messages"] = can_edit_messages
        if can_pin_messages is not None:
            params["can_pin_messages"] = can_pin_messages
        if can_manage_topics is not None:
            params["can_manage_topics"] = can_manage_topics
        if can_manage_direct_messages is not None:
            params["can_manage_direct_messages"] = can_manage_direct_messages
        if can_manage_tags is not None:
            params["can_manage_tags"] = can_manage_tags
        if can_send_welcome_messages is not None:
            params["can_send_welcome_messages"] = can_send_welcome_messages
        response = await self.call_api("promoteChatMember", **params)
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
        params: dict[str, object] = {"chat_id": chat_id, "user_id": user_id}
        if tag is not None:
            params["tag"] = tag
        response = await self.call_api("setChatMemberTag", **params)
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
        params: dict[str, object] = {"chat_id": chat_id, "permissions": permissions}
        if use_independent_chat_permissions is not None:
            params["use_independent_chat_permissions"] = (
                use_independent_chat_permissions
            )
        response = await self.call_api("setChatPermissions", **params)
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
        params: dict[str, object] = {"chat_id": chat_id}
        if name is not None:
            params["name"] = name
        if expire_date is not None:
            params["expire_date"] = expire_date
        if member_limit is not None:
            params["member_limit"] = member_limit
        if creates_join_request is not None:
            params["creates_join_request"] = creates_join_request
        response = await self.call_api("createChatInviteLink", **params)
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
        params: dict[str, object] = {"chat_id": chat_id, "invite_link": invite_link}
        if name is not None:
            params["name"] = name
        if expire_date is not None:
            params["expire_date"] = expire_date
        if member_limit is not None:
            params["member_limit"] = member_limit
        if creates_join_request is not None:
            params["creates_join_request"] = creates_join_request
        response = await self.call_api("editChatInviteLink", **params)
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
        params: dict[str, object] = {
            "chat_id": chat_id,
            "subscription_period": subscription_period,
            "subscription_price": subscription_price,
        }
        if name is not None:
            params["name"] = name
        response = await self.call_api("createChatSubscriptionInviteLink", **params)
        return ChatInviteLink.model_validate(response)

    async def edit_chat_subscription_invite_link(
        self,
        *,
        chat_id: int | str,
        invite_link: str,
        name: str | None = None,
    ) -> ChatInviteLink:
        """https://core.telegram.org/bots/api#editchatsubscriptioninvitelink"""
        params: dict[str, object] = {"chat_id": chat_id, "invite_link": invite_link}
        if name is not None:
            params["name"] = name
        response = await self.call_api("editChatSubscriptionInviteLink", **params)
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
        params: dict[str, object] = {"chat_id": chat_id}
        if description is not None:
            params["description"] = description
        response = await self.call_api("setChatDescription", **params)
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
        params: dict[str, object] = {"chat_id": chat_id, "message_id": message_id}
        if business_connection_id is not None:
            params["business_connection_id"] = business_connection_id
        if disable_notification is not None:
            params["disable_notification"] = disable_notification
        response = await self.call_api("pinChatMessage", **params)
        return _type_adapter(Literal[True]).validate_python(response)

    async def unpin_chat_message(
        self,
        *,
        business_connection_id: str | None = None,
        chat_id: int | str,
        message_id: int | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#unpinchatmessage"""
        params: dict[str, object] = {"chat_id": chat_id}
        if business_connection_id is not None:
            params["business_connection_id"] = business_connection_id
        if message_id is not None:
            params["message_id"] = message_id
        response = await self.call_api("unpinChatMessage", **params)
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
        params: dict[str, object] = {"chat_id": chat_id}
        if return_bots is not None:
            params["return_bots"] = return_bots
        response = await self.call_api("getChatAdministrators", **params)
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
        params: dict[str, object] = {"chat_id": chat_id, "name": name}
        if icon_color is not None:
            params["icon_color"] = icon_color
        if icon_custom_emoji_id is not None:
            params["icon_custom_emoji_id"] = icon_custom_emoji_id
        response = await self.call_api("createForumTopic", **params)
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
        params: dict[str, object] = {
            "chat_id": chat_id,
            "message_thread_id": message_thread_id,
        }
        if name is not None:
            params["name"] = name
        if icon_custom_emoji_id is not None:
            params["icon_custom_emoji_id"] = icon_custom_emoji_id
        response = await self.call_api("editForumTopic", **params)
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
        params: dict[str, object] = {"callback_query_id": callback_query_id}
        if text is not None:
            params["text"] = text
        if show_alert is not None:
            params["show_alert"] = show_alert
        if url is not None:
            params["url"] = url
        if cache_time is not None:
            params["cache_time"] = cache_time
        response = await self.call_api("answerCallbackQuery", **params)
        return _type_adapter(Literal[True]).validate_python(response)

    async def answer_widget_query(
        self,
        *,
        widget_query_id: str,
        data: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#answerwidgetquery"""
        params: dict[str, object] = {"widget_query_id": widget_query_id}
        if data is not None:
            params["data"] = data
        response = await self.call_api("answerWidgetQuery", **params)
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
        params: dict[str, object] = {
            "user_id": user_id,
            "is_access_restricted": is_access_restricted,
        }
        if added_user_ids is not None:
            params["added_user_ids"] = added_user_ids
        response = await self.call_api("setManagedBotAccessSettings", **params)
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
        params: dict[str, object] = {}
        if supports_inline_queries is not None:
            params["supports_inline_queries"] = supports_inline_queries
        if inline_query_placeholder is not None:
            params["inline_query_placeholder"] = inline_query_placeholder
        if needs_inline_query_location is not None:
            params["needs_inline_query_location"] = needs_inline_query_location
        if inline_feedback_share_denominator is not None:
            params["inline_feedback_share_denominator"] = (
                inline_feedback_share_denominator
            )
        if can_join_groups is not None:
            params["can_join_groups"] = can_join_groups
        if can_read_all_group_messages is not None:
            params["can_read_all_group_messages"] = can_read_all_group_messages
        if can_connect_to_business is not None:
            params["can_connect_to_business"] = can_connect_to_business
        if can_manage_bots is not None:
            params["can_manage_bots"] = can_manage_bots
        if supports_guest_queries is not None:
            params["supports_guest_queries"] = supports_guest_queries
        if supports_join_request_queries is not None:
            params["supports_join_request_queries"] = supports_join_request_queries
        if has_topics_enabled is not None:
            params["has_topics_enabled"] = has_topics_enabled
        if allows_users_to_create_topics is not None:
            params["allows_users_to_create_topics"] = allows_users_to_create_topics
        if has_topic_sidebar is not None:
            params["has_topic_sidebar"] = has_topic_sidebar
        if can_communicate_with_bots is not None:
            params["can_communicate_with_bots"] = can_communicate_with_bots
        if callback_query_mode is not None:
            params["callback_query_mode"] = callback_query_mode
        response = await self.call_api("setMySettings", **params)
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_my_commands(
        self,
        *,
        commands: list[BotCommand],
        scope: BotCommandScope | None = None,
        language_code: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setmycommands"""
        params: dict[str, object] = {"commands": commands}
        if scope is not None:
            params["scope"] = scope
        if language_code is not None:
            params["language_code"] = language_code
        response = await self.call_api("setMyCommands", **params)
        return _type_adapter(Literal[True]).validate_python(response)

    async def delete_my_commands(
        self,
        *,
        scope: BotCommandScope | None = None,
        language_code: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deletemycommands"""
        params: dict[str, object] = {}
        if scope is not None:
            params["scope"] = scope
        if language_code is not None:
            params["language_code"] = language_code
        response = await self.call_api("deleteMyCommands", **params)
        return _type_adapter(Literal[True]).validate_python(response)

    async def get_my_commands(
        self,
        *,
        scope: BotCommandScope | None = None,
        language_code: str | None = None,
    ) -> list[BotCommand]:
        """https://core.telegram.org/bots/api#getmycommands"""
        params: dict[str, object] = {}
        if scope is not None:
            params["scope"] = scope
        if language_code is not None:
            params["language_code"] = language_code
        response = await self.call_api("getMyCommands", **params)
        return _type_adapter(list[BotCommand]).validate_python(response)

    async def set_my_name(
        self,
        *,
        name: str | None = None,
        language_code: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setmyname"""
        params: dict[str, object] = {}
        if name is not None:
            params["name"] = name
        if language_code is not None:
            params["language_code"] = language_code
        response = await self.call_api("setMyName", **params)
        return _type_adapter(Literal[True]).validate_python(response)

    async def get_my_name(
        self,
        *,
        language_code: str | None = None,
    ) -> BotName:
        """https://core.telegram.org/bots/api#getmyname"""
        params: dict[str, object] = {}
        if language_code is not None:
            params["language_code"] = language_code
        response = await self.call_api("getMyName", **params)
        return BotName.model_validate(response)

    async def set_my_description(
        self,
        *,
        description: str | None = None,
        language_code: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setmydescription"""
        params: dict[str, object] = {}
        if description is not None:
            params["description"] = description
        if language_code is not None:
            params["language_code"] = language_code
        response = await self.call_api("setMyDescription", **params)
        return _type_adapter(Literal[True]).validate_python(response)

    async def get_my_description(
        self,
        *,
        language_code: str | None = None,
    ) -> BotDescription:
        """https://core.telegram.org/bots/api#getmydescription"""
        params: dict[str, object] = {}
        if language_code is not None:
            params["language_code"] = language_code
        response = await self.call_api("getMyDescription", **params)
        return BotDescription.model_validate(response)

    async def set_my_short_description(
        self,
        *,
        short_description: str | None = None,
        language_code: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setmyshortdescription"""
        params: dict[str, object] = {}
        if short_description is not None:
            params["short_description"] = short_description
        if language_code is not None:
            params["language_code"] = language_code
        response = await self.call_api("setMyShortDescription", **params)
        return _type_adapter(Literal[True]).validate_python(response)

    async def get_my_short_description(
        self,
        *,
        language_code: str | None = None,
    ) -> BotShortDescription:
        """https://core.telegram.org/bots/api#getmyshortdescription"""
        params: dict[str, object] = {}
        if language_code is not None:
            params["language_code"] = language_code
        response = await self.call_api("getMyShortDescription", **params)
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
        params: dict[str, object] = {}
        if chat_id is not None:
            params["chat_id"] = chat_id
        if menu_button is not None:
            params["menu_button"] = menu_button
        response = await self.call_api("setChatMenuButton", **params)
        return _type_adapter(Literal[True]).validate_python(response)

    async def get_chat_menu_button(
        self,
        *,
        chat_id: int | None = None,
    ) -> MenuButton:
        """https://core.telegram.org/bots/api#getchatmenubutton"""
        params: dict[str, object] = {}
        if chat_id is not None:
            params["chat_id"] = chat_id
        response = await self.call_api("getChatMenuButton", **params)
        return _type_adapter(MenuButton).validate_python(response)

    async def set_my_default_administrator_rights(
        self,
        *,
        rights: ChatAdministratorRights | None = None,
        for_channels: bool | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setmydefaultadministratorrights"""
        params: dict[str, object] = {}
        if rights is not None:
            params["rights"] = rights
        if for_channels is not None:
            params["for_channels"] = for_channels
        response = await self.call_api("setMyDefaultAdministratorRights", **params)
        return _type_adapter(Literal[True]).validate_python(response)

    async def get_my_default_administrator_rights(
        self,
        *,
        for_channels: bool | None = None,
    ) -> ChatAdministratorRights:
        """https://core.telegram.org/bots/api#getmydefaultadministratorrights"""
        params: dict[str, object] = {}
        if for_channels is not None:
            params["for_channels"] = for_channels
        response = await self.call_api("getMyDefaultAdministratorRights", **params)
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
        params: dict[str, object] = {"gift_id": gift_id}
        if user_id is not None:
            params["user_id"] = user_id
        if chat_id is not None:
            params["chat_id"] = chat_id
        if pay_for_upgrade is not None:
            params["pay_for_upgrade"] = pay_for_upgrade
        if text is not None:
            params["text"] = text
        if text_parse_mode is not None:
            params["text_parse_mode"] = text_parse_mode
        if text_entities is not None:
            params["text_entities"] = text_entities
        response = await self.call_api("sendGift", **params)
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
        params: dict[str, object] = {
            "user_id": user_id,
            "month_count": month_count,
            "star_count": star_count,
        }
        if text is not None:
            params["text"] = text
        if text_parse_mode is not None:
            params["text_parse_mode"] = text_parse_mode
        if text_entities is not None:
            params["text_entities"] = text_entities
        response = await self.call_api("giftPremiumSubscription", **params)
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
        params: dict[str, object] = {"user_id": user_id}
        if custom_description is not None:
            params["custom_description"] = custom_description
        if custom_description_parse_mode is not None:
            params["custom_description_parse_mode"] = custom_description_parse_mode
        if custom_description_entities is not None:
            params["custom_description_entities"] = custom_description_entities
        response = await self.call_api("verifyUser", **params)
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
        params: dict[str, object] = {"chat_id": chat_id}
        if custom_description is not None:
            params["custom_description"] = custom_description
        if custom_description_parse_mode is not None:
            params["custom_description_parse_mode"] = custom_description_parse_mode
        if custom_description_entities is not None:
            params["custom_description_entities"] = custom_description_entities
        response = await self.call_api("verifyChat", **params)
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
        params: dict[str, object] = {
            "business_connection_id": business_connection_id,
            "first_name": first_name,
        }
        if last_name is not None:
            params["last_name"] = last_name
        response = await self.call_api("setBusinessAccountName", **params)
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_business_account_username(
        self,
        *,
        business_connection_id: str,
        username: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setbusinessaccountusername"""
        params: dict[str, object] = {"business_connection_id": business_connection_id}
        if username is not None:
            params["username"] = username
        response = await self.call_api("setBusinessAccountUsername", **params)
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_business_account_bio(
        self,
        *,
        business_connection_id: str,
        bio: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setbusinessaccountbio"""
        params: dict[str, object] = {"business_connection_id": business_connection_id}
        if bio is not None:
            params["bio"] = bio
        response = await self.call_api("setBusinessAccountBio", **params)
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_business_account_profile_photo(
        self,
        *,
        business_connection_id: str,
        photo: InputProfilePhoto,
        is_public: bool | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setbusinessaccountprofilephoto"""
        params: dict[str, object] = {
            "business_connection_id": business_connection_id,
            "photo": photo,
        }
        if is_public is not None:
            params["is_public"] = is_public
        response = await self.call_api("setBusinessAccountProfilePhoto", **params)
        return _type_adapter(Literal[True]).validate_python(response)

    async def remove_business_account_profile_photo(
        self,
        *,
        business_connection_id: str,
        is_public: bool | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#removebusinessaccountprofilephoto"""
        params: dict[str, object] = {"business_connection_id": business_connection_id}
        if is_public is not None:
            params["is_public"] = is_public
        response = await self.call_api("removeBusinessAccountProfilePhoto", **params)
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
        params: dict[str, object] = {"business_connection_id": business_connection_id}
        if exclude_unsaved is not None:
            params["exclude_unsaved"] = exclude_unsaved
        if exclude_saved is not None:
            params["exclude_saved"] = exclude_saved
        if exclude_unlimited is not None:
            params["exclude_unlimited"] = exclude_unlimited
        if exclude_limited_upgradable is not None:
            params["exclude_limited_upgradable"] = exclude_limited_upgradable
        if exclude_limited_non_upgradable is not None:
            params["exclude_limited_non_upgradable"] = exclude_limited_non_upgradable
        if exclude_unique is not None:
            params["exclude_unique"] = exclude_unique
        if exclude_from_blockchain is not None:
            params["exclude_from_blockchain"] = exclude_from_blockchain
        if sort_by_price is not None:
            params["sort_by_price"] = sort_by_price
        if offset is not None:
            params["offset"] = offset
        if limit is not None:
            params["limit"] = limit
        response = await self.call_api("getBusinessAccountGifts", **params)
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
        params: dict[str, object] = {"user_id": user_id}
        if exclude_unlimited is not None:
            params["exclude_unlimited"] = exclude_unlimited
        if exclude_limited_upgradable is not None:
            params["exclude_limited_upgradable"] = exclude_limited_upgradable
        if exclude_limited_non_upgradable is not None:
            params["exclude_limited_non_upgradable"] = exclude_limited_non_upgradable
        if exclude_from_blockchain is not None:
            params["exclude_from_blockchain"] = exclude_from_blockchain
        if exclude_unique is not None:
            params["exclude_unique"] = exclude_unique
        if sort_by_price is not None:
            params["sort_by_price"] = sort_by_price
        if offset is not None:
            params["offset"] = offset
        if limit is not None:
            params["limit"] = limit
        response = await self.call_api("getUserGifts", **params)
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
        params: dict[str, object] = {"chat_id": chat_id}
        if exclude_unsaved is not None:
            params["exclude_unsaved"] = exclude_unsaved
        if exclude_saved is not None:
            params["exclude_saved"] = exclude_saved
        if exclude_unlimited is not None:
            params["exclude_unlimited"] = exclude_unlimited
        if exclude_limited_upgradable is not None:
            params["exclude_limited_upgradable"] = exclude_limited_upgradable
        if exclude_limited_non_upgradable is not None:
            params["exclude_limited_non_upgradable"] = exclude_limited_non_upgradable
        if exclude_from_blockchain is not None:
            params["exclude_from_blockchain"] = exclude_from_blockchain
        if exclude_unique is not None:
            params["exclude_unique"] = exclude_unique
        if sort_by_price is not None:
            params["sort_by_price"] = sort_by_price
        if offset is not None:
            params["offset"] = offset
        if limit is not None:
            params["limit"] = limit
        response = await self.call_api("getChatGifts", **params)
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
        params: dict[str, object] = {
            "business_connection_id": business_connection_id,
            "owned_gift_id": owned_gift_id,
        }
        if keep_original_details is not None:
            params["keep_original_details"] = keep_original_details
        if star_count is not None:
            params["star_count"] = star_count
        response = await self.call_api("upgradeGift", **params)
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
        params: dict[str, object] = {
            "business_connection_id": business_connection_id,
            "owned_gift_id": owned_gift_id,
            "new_owner_chat_id": new_owner_chat_id,
        }
        if star_count is not None:
            params["star_count"] = star_count
        response = await self.call_api("transferGift", **params)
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
        params: dict[str, object] = {
            "business_connection_id": business_connection_id,
            "content": content,
            "active_period": active_period,
        }
        if caption is not None:
            params["caption"] = caption
        if parse_mode is not None:
            params["parse_mode"] = parse_mode
        if caption_entities is not None:
            params["caption_entities"] = caption_entities
        if areas is not None:
            params["areas"] = areas
        if post_to_chat_page is not None:
            params["post_to_chat_page"] = post_to_chat_page
        if protect_content is not None:
            params["protect_content"] = protect_content
        response = await self.call_api("postStory", **params)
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
        params: dict[str, object] = {
            "business_connection_id": business_connection_id,
            "from_chat_id": from_chat_id,
            "from_story_id": from_story_id,
            "active_period": active_period,
        }
        if post_to_chat_page is not None:
            params["post_to_chat_page"] = post_to_chat_page
        if protect_content is not None:
            params["protect_content"] = protect_content
        response = await self.call_api("repostStory", **params)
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
        params: dict[str, object] = {
            "business_connection_id": business_connection_id,
            "story_id": story_id,
            "content": content,
        }
        if caption is not None:
            params["caption"] = caption
        if parse_mode is not None:
            params["parse_mode"] = parse_mode
        if caption_entities is not None:
            params["caption_entities"] = caption_entities
        if areas is not None:
            params["areas"] = areas
        response = await self.call_api("editStory", **params)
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
        params: dict[str, object] = {"user_id": user_id, "result": result}
        if allow_user_chats is not None:
            params["allow_user_chats"] = allow_user_chats
        if allow_bot_chats is not None:
            params["allow_bot_chats"] = allow_bot_chats
        if allow_group_chats is not None:
            params["allow_group_chats"] = allow_group_chats
        if allow_channel_chats is not None:
            params["allow_channel_chats"] = allow_channel_chats
        response = await self.call_api("savePreparedInlineMessage", **params)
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
        params: dict[str, object] = {}
        if business_connection_id is not None:
            params["business_connection_id"] = business_connection_id
        if chat_id is not None:
            params["chat_id"] = chat_id
        if message_id is not None:
            params["message_id"] = message_id
        if inline_message_id is not None:
            params["inline_message_id"] = inline_message_id
        if text is not None:
            params["text"] = text
        if parse_mode is not None:
            params["parse_mode"] = parse_mode
        if entities is not None:
            params["entities"] = entities
        if link_preview_options is not None:
            params["link_preview_options"] = link_preview_options
        if rich_message is not None:
            params["rich_message"] = rich_message
        if reply_markup is not None:
            params["reply_markup"] = reply_markup
        response = await self.call_api("editMessageText", **params)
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
        params: dict[str, object] = {}
        if business_connection_id is not None:
            params["business_connection_id"] = business_connection_id
        if chat_id is not None:
            params["chat_id"] = chat_id
        if message_id is not None:
            params["message_id"] = message_id
        if inline_message_id is not None:
            params["inline_message_id"] = inline_message_id
        if caption is not None:
            params["caption"] = caption
        if parse_mode is not None:
            params["parse_mode"] = parse_mode
        if caption_entities is not None:
            params["caption_entities"] = caption_entities
        if show_caption_above_media is not None:
            params["show_caption_above_media"] = show_caption_above_media
        if reply_markup is not None:
            params["reply_markup"] = reply_markup
        response = await self.call_api("editMessageCaption", **params)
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
        params: dict[str, object] = {"media": media}
        if business_connection_id is not None:
            params["business_connection_id"] = business_connection_id
        if chat_id is not None:
            params["chat_id"] = chat_id
        if message_id is not None:
            params["message_id"] = message_id
        if inline_message_id is not None:
            params["inline_message_id"] = inline_message_id
        if reply_markup is not None:
            params["reply_markup"] = reply_markup
        response = await self.call_api("editMessageMedia", **params)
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
        params: dict[str, object] = {"latitude": latitude, "longitude": longitude}
        if business_connection_id is not None:
            params["business_connection_id"] = business_connection_id
        if chat_id is not None:
            params["chat_id"] = chat_id
        if message_id is not None:
            params["message_id"] = message_id
        if inline_message_id is not None:
            params["inline_message_id"] = inline_message_id
        if live_period is not None:
            params["live_period"] = live_period
        if horizontal_accuracy is not None:
            params["horizontal_accuracy"] = horizontal_accuracy
        if heading is not None:
            params["heading"] = heading
        if proximity_alert_radius is not None:
            params["proximity_alert_radius"] = proximity_alert_radius
        if reply_markup is not None:
            params["reply_markup"] = reply_markup
        response = await self.call_api("editMessageLiveLocation", **params)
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
        params: dict[str, object] = {}
        if business_connection_id is not None:
            params["business_connection_id"] = business_connection_id
        if chat_id is not None:
            params["chat_id"] = chat_id
        if message_id is not None:
            params["message_id"] = message_id
        if inline_message_id is not None:
            params["inline_message_id"] = inline_message_id
        if reply_markup is not None:
            params["reply_markup"] = reply_markup
        response = await self.call_api("stopMessageLiveLocation", **params)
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
        params: dict[str, object] = {
            "business_connection_id": business_connection_id,
            "chat_id": chat_id,
            "message_id": message_id,
            "checklist": checklist,
        }
        if reply_markup is not None:
            params["reply_markup"] = reply_markup
        response = await self.call_api("editMessageChecklist", **params)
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
        params: dict[str, object] = {}
        if chat_id is not None:
            params["chat_id"] = chat_id
        if message_id is not None:
            params["message_id"] = message_id
        if inline_message_id is not None:
            params["inline_message_id"] = inline_message_id
        if public_data is not None:
            params["public_data"] = public_data
        if chat_data is not None:
            params["chat_data"] = chat_data
        response = await self.call_api("editMessageWidgetData", **params)
        return _type_adapter(Literal[True]).validate_python(response)

    async def edit_shared_widget_data(
        self,
        *,
        widget_id: str,
        public_data: str,
        cache_time: int | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#editsharedwidgetdata"""
        params: dict[str, object] = {"widget_id": widget_id, "public_data": public_data}
        if cache_time is not None:
            params["cache_time"] = cache_time
        response = await self.call_api("editSharedWidgetData", **params)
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
        params: dict[str, object] = {}
        if business_connection_id is not None:
            params["business_connection_id"] = business_connection_id
        if chat_id is not None:
            params["chat_id"] = chat_id
        if message_id is not None:
            params["message_id"] = message_id
        if inline_message_id is not None:
            params["inline_message_id"] = inline_message_id
        if reply_markup is not None:
            params["reply_markup"] = reply_markup
        response = await self.call_api("editMessageReplyMarkup", **params)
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
        params: dict[str, object] = {"chat_id": chat_id, "message_id": message_id}
        if business_connection_id is not None:
            params["business_connection_id"] = business_connection_id
        if reply_markup is not None:
            params["reply_markup"] = reply_markup
        response = await self.call_api("stopPoll", **params)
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
        params: dict[str, object] = {
            "chat_id": chat_id,
            "receiver_user_id": receiver_user_id,
            "ephemeral_message_id": ephemeral_message_id,
        }
        if text is not None:
            params["text"] = text
        if parse_mode is not None:
            params["parse_mode"] = parse_mode
        if entities is not None:
            params["entities"] = entities
        if rich_message is not None:
            params["rich_message"] = rich_message
        if link_preview_options is not None:
            params["link_preview_options"] = link_preview_options
        if reply_markup is not None:
            params["reply_markup"] = reply_markup
        response = await self.call_api("editEphemeralMessageText", **params)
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
        params: dict[str, object] = {
            "chat_id": chat_id,
            "receiver_user_id": receiver_user_id,
            "ephemeral_message_id": ephemeral_message_id,
            "media": media,
        }
        if reply_markup is not None:
            params["reply_markup"] = reply_markup
        response = await self.call_api("editEphemeralMessageMedia", **params)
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
        params: dict[str, object] = {
            "chat_id": chat_id,
            "receiver_user_id": receiver_user_id,
            "ephemeral_message_id": ephemeral_message_id,
        }
        if caption is not None:
            params["caption"] = caption
        if parse_mode is not None:
            params["parse_mode"] = parse_mode
        if caption_entities is not None:
            params["caption_entities"] = caption_entities
        if show_caption_above_media is not None:
            params["show_caption_above_media"] = show_caption_above_media
        if reply_markup is not None:
            params["reply_markup"] = reply_markup
        response = await self.call_api("editEphemeralMessageCaption", **params)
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
        params: dict[str, object] = {
            "chat_id": chat_id,
            "receiver_user_id": receiver_user_id,
            "ephemeral_message_id": ephemeral_message_id,
        }
        if reply_markup is not None:
            params["reply_markup"] = reply_markup
        response = await self.call_api("editEphemeralMessageReplyMarkup", **params)
        return _type_adapter(Literal[True]).validate_python(response)

    async def approve_suggested_post(
        self,
        *,
        chat_id: int,
        message_id: int,
        send_date: int | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#approvesuggestedpost"""
        params: dict[str, object] = {"chat_id": chat_id, "message_id": message_id}
        if send_date is not None:
            params["send_date"] = send_date
        response = await self.call_api("approveSuggestedPost", **params)
        return _type_adapter(Literal[True]).validate_python(response)

    async def decline_suggested_post(
        self,
        *,
        chat_id: int,
        message_id: int,
        comment: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#declinesuggestedpost"""
        params: dict[str, object] = {"chat_id": chat_id, "message_id": message_id}
        if comment is not None:
            params["comment"] = comment
        response = await self.call_api("declineSuggestedPost", **params)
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
        params: dict[str, object] = {"chat_id": chat_id, "message_id": message_id}
        if user_id is not None:
            params["user_id"] = user_id
        if actor_chat_id is not None:
            params["actor_chat_id"] = actor_chat_id
        response = await self.call_api("deleteMessageReaction", **params)
        return _type_adapter(Literal[True]).validate_python(response)

    async def delete_all_message_reactions(
        self,
        *,
        chat_id: int | str,
        user_id: int | None = None,
        actor_chat_id: int | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deleteallmessagereactions"""
        params: dict[str, object] = {"chat_id": chat_id}
        if user_id is not None:
            params["user_id"] = user_id
        if actor_chat_id is not None:
            params["actor_chat_id"] = actor_chat_id
        response = await self.call_api("deleteAllMessageReactions", **params)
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
        params: dict[str, object] = {"sticker": sticker}
        if business_connection_id is not None:
            params["business_connection_id"] = business_connection_id
        if chat_id is not None:
            params["chat_id"] = chat_id
        if message_thread_id is not None:
            params["message_thread_id"] = message_thread_id
        if direct_messages_topic_id is not None:
            params["direct_messages_topic_id"] = direct_messages_topic_id
        if ephemeral_message_parameters is not None:
            params["ephemeral_message_parameters"] = ephemeral_message_parameters
        if emoji is not None:
            params["emoji"] = emoji
        if disable_notification is not None:
            params["disable_notification"] = disable_notification
        if protect_content is not None:
            params["protect_content"] = protect_content
        if allow_paid_broadcast is not None:
            params["allow_paid_broadcast"] = allow_paid_broadcast
        if message_effect_id is not None:
            params["message_effect_id"] = message_effect_id
        if suggested_post_parameters is not None:
            params["suggested_post_parameters"] = suggested_post_parameters
        if reply_parameters is not None:
            params["reply_parameters"] = reply_parameters
        if reply_markup is not None:
            params["reply_markup"] = reply_markup
        response = await self.call_api("sendSticker", **params)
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
        params: dict[str, object] = {
            "user_id": user_id,
            "name": name,
            "title": title,
            "stickers": stickers,
        }
        if sticker_type is not None:
            params["sticker_type"] = sticker_type
        if needs_repainting is not None:
            params["needs_repainting"] = needs_repainting
        response = await self.call_api("createNewStickerSet", **params)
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
        params: dict[str, object] = {"sticker": sticker}
        if keywords is not None:
            params["keywords"] = keywords
        response = await self.call_api("setStickerKeywords", **params)
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_sticker_mask_position(
        self,
        *,
        sticker: str,
        mask_position: MaskPosition | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setstickermaskposition"""
        params: dict[str, object] = {"sticker": sticker}
        if mask_position is not None:
            params["mask_position"] = mask_position
        response = await self.call_api("setStickerMaskPosition", **params)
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
        params: dict[str, object] = {"name": name, "user_id": user_id, "format": format}
        if thumbnail is not None:
            params["thumbnail"] = thumbnail
        response = await self.call_api("setStickerSetThumbnail", **params)
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_custom_emoji_sticker_set_thumbnail(
        self,
        *,
        name: str,
        custom_emoji_id: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setcustomemojistickersetthumbnail"""
        params: dict[str, object] = {"name": name}
        if custom_emoji_id is not None:
            params["custom_emoji_id"] = custom_emoji_id
        response = await self.call_api("setCustomEmojiStickerSetThumbnail", **params)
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
        params: dict[str, object] = {"rich_message": rich_message}
        if business_connection_id is not None:
            params["business_connection_id"] = business_connection_id
        if chat_id is not None:
            params["chat_id"] = chat_id
        if message_thread_id is not None:
            params["message_thread_id"] = message_thread_id
        if direct_messages_topic_id is not None:
            params["direct_messages_topic_id"] = direct_messages_topic_id
        if ephemeral_message_parameters is not None:
            params["ephemeral_message_parameters"] = ephemeral_message_parameters
        if disable_notification is not None:
            params["disable_notification"] = disable_notification
        if protect_content is not None:
            params["protect_content"] = protect_content
        if allow_paid_broadcast is not None:
            params["allow_paid_broadcast"] = allow_paid_broadcast
        if message_effect_id is not None:
            params["message_effect_id"] = message_effect_id
        if suggested_post_parameters is not None:
            params["suggested_post_parameters"] = suggested_post_parameters
        if reply_parameters is not None:
            params["reply_parameters"] = reply_parameters
        if reply_markup is not None:
            params["reply_markup"] = reply_markup
        response = await self.call_api("sendRichMessage", **params)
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
        params: dict[str, object] = {
            "chat_id": chat_id,
            "draft_id": draft_id,
            "rich_message": rich_message,
        }
        if message_thread_id is not None:
            params["message_thread_id"] = message_thread_id
        if can_stop is not None:
            params["can_stop"] = can_stop
        if keep_on_stop is not None:
            params["keep_on_stop"] = keep_on_stop
        response = await self.call_api("sendRichMessageDraft", **params)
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
        params: dict[str, object] = {
            "inline_query_id": inline_query_id,
            "results": results,
        }
        if cache_time is not None:
            params["cache_time"] = cache_time
        if is_personal is not None:
            params["is_personal"] = is_personal
        if next_offset is not None:
            params["next_offset"] = next_offset
        if button is not None:
            params["button"] = button
        response = await self.call_api("answerInlineQuery", **params)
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
        params: dict[str, object] = {
            "chat_id": chat_id,
            "title": title,
            "description": description,
            "payload": payload,
            "currency": currency,
            "prices": prices,
        }
        if message_thread_id is not None:
            params["message_thread_id"] = message_thread_id
        if direct_messages_topic_id is not None:
            params["direct_messages_topic_id"] = direct_messages_topic_id
        if provider_token is not None:
            params["provider_token"] = provider_token
        if max_tip_amount is not None:
            params["max_tip_amount"] = max_tip_amount
        if suggested_tip_amounts is not None:
            params["suggested_tip_amounts"] = suggested_tip_amounts
        if start_parameter is not None:
            params["start_parameter"] = start_parameter
        if provider_data is not None:
            params["provider_data"] = provider_data
        if photo_url is not None:
            params["photo_url"] = photo_url
        if photo_size is not None:
            params["photo_size"] = photo_size
        if photo_width is not None:
            params["photo_width"] = photo_width
        if photo_height is not None:
            params["photo_height"] = photo_height
        if need_name is not None:
            params["need_name"] = need_name
        if need_phone_number is not None:
            params["need_phone_number"] = need_phone_number
        if need_email is not None:
            params["need_email"] = need_email
        if need_shipping_address is not None:
            params["need_shipping_address"] = need_shipping_address
        if send_phone_number_to_provider is not None:
            params["send_phone_number_to_provider"] = send_phone_number_to_provider
        if send_email_to_provider is not None:
            params["send_email_to_provider"] = send_email_to_provider
        if is_flexible is not None:
            params["is_flexible"] = is_flexible
        if disable_notification is not None:
            params["disable_notification"] = disable_notification
        if protect_content is not None:
            params["protect_content"] = protect_content
        if allow_paid_broadcast is not None:
            params["allow_paid_broadcast"] = allow_paid_broadcast
        if message_effect_id is not None:
            params["message_effect_id"] = message_effect_id
        if suggested_post_parameters is not None:
            params["suggested_post_parameters"] = suggested_post_parameters
        if reply_parameters is not None:
            params["reply_parameters"] = reply_parameters
        if reply_markup is not None:
            params["reply_markup"] = reply_markup
        response = await self.call_api("sendInvoice", **params)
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
        params: dict[str, object] = {
            "title": title,
            "description": description,
            "payload": payload,
            "currency": currency,
            "prices": prices,
        }
        if business_connection_id is not None:
            params["business_connection_id"] = business_connection_id
        if provider_token is not None:
            params["provider_token"] = provider_token
        if subscription_period is not None:
            params["subscription_period"] = subscription_period
        if max_tip_amount is not None:
            params["max_tip_amount"] = max_tip_amount
        if suggested_tip_amounts is not None:
            params["suggested_tip_amounts"] = suggested_tip_amounts
        if provider_data is not None:
            params["provider_data"] = provider_data
        if photo_url is not None:
            params["photo_url"] = photo_url
        if photo_size is not None:
            params["photo_size"] = photo_size
        if photo_width is not None:
            params["photo_width"] = photo_width
        if photo_height is not None:
            params["photo_height"] = photo_height
        if need_name is not None:
            params["need_name"] = need_name
        if need_phone_number is not None:
            params["need_phone_number"] = need_phone_number
        if need_email is not None:
            params["need_email"] = need_email
        if need_shipping_address is not None:
            params["need_shipping_address"] = need_shipping_address
        if send_phone_number_to_provider is not None:
            params["send_phone_number_to_provider"] = send_phone_number_to_provider
        if send_email_to_provider is not None:
            params["send_email_to_provider"] = send_email_to_provider
        if is_flexible is not None:
            params["is_flexible"] = is_flexible
        response = await self.call_api("createInvoiceLink", **params)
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
        params: dict[str, object] = {"shipping_query_id": shipping_query_id, "ok": ok}
        if shipping_options is not None:
            params["shipping_options"] = shipping_options
        if error_message is not None:
            params["error_message"] = error_message
        response = await self.call_api("answerShippingQuery", **params)
        return _type_adapter(Literal[True]).validate_python(response)

    async def answer_pre_checkout_query(
        self,
        *,
        pre_checkout_query_id: str,
        ok: bool,
        error_message: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#answerprecheckoutquery"""
        params: dict[str, object] = {
            "pre_checkout_query_id": pre_checkout_query_id,
            "ok": ok,
        }
        if error_message is not None:
            params["error_message"] = error_message
        response = await self.call_api("answerPreCheckoutQuery", **params)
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
        params: dict[str, object] = {}
        if offset is not None:
            params["offset"] = offset
        if limit is not None:
            params["limit"] = limit
        response = await self.call_api("getStarTransactions", **params)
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
        params: dict[str, object] = {
            "chat_id": chat_id,
            "game_short_name": game_short_name,
        }
        if business_connection_id is not None:
            params["business_connection_id"] = business_connection_id
        if message_thread_id is not None:
            params["message_thread_id"] = message_thread_id
        if disable_notification is not None:
            params["disable_notification"] = disable_notification
        if protect_content is not None:
            params["protect_content"] = protect_content
        if allow_paid_broadcast is not None:
            params["allow_paid_broadcast"] = allow_paid_broadcast
        if message_effect_id is not None:
            params["message_effect_id"] = message_effect_id
        if reply_parameters is not None:
            params["reply_parameters"] = reply_parameters
        if reply_markup is not None:
            params["reply_markup"] = reply_markup
        response = await self.call_api("sendGame", **params)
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
        params: dict[str, object] = {"user_id": user_id, "score": score}
        if force is not None:
            params["force"] = force
        if disable_edit_message is not None:
            params["disable_edit_message"] = disable_edit_message
        if chat_id is not None:
            params["chat_id"] = chat_id
        if message_id is not None:
            params["message_id"] = message_id
        if inline_message_id is not None:
            params["inline_message_id"] = inline_message_id
        response = await self.call_api("setGameScore", **params)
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
        params: dict[str, object] = {"user_id": user_id}
        if chat_id is not None:
            params["chat_id"] = chat_id
        if message_id is not None:
            params["message_id"] = message_id
        if inline_message_id is not None:
            params["inline_message_id"] = inline_message_id
        response = await self.call_api("getGameHighScores", **params)
        return _type_adapter(list[GameHighScore]).validate_python(response)
