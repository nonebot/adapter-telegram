# Telegram Bot API 10.5，由 scripts/generate.py 生成。
from typing import TYPE_CHECKING, Literal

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

if TYPE_CHECKING:
    from typing_extensions import TypeForm

    RESULT_TYPES: dict[str, TypeForm[object]]

RESULT_TYPES = {
    "getUpdates": list[Update],
    "setWebhook": Literal[True],
    "deleteWebhook": Literal[True],
    "getWebhookInfo": WebhookInfo,
    "getMe": BotFullInfo,
    "logOut": Literal[True],
    "close": Literal[True],
    "sendMessage": Message,
    "forwardMessage": Message,
    "forwardMessages": list[MessageId],
    "copyMessage": MessageId,
    "copyMessages": list[MessageId],
    "sendPhoto": Message,
    "sendLivePhoto": Message,
    "sendAudio": Message,
    "sendDocument": Message,
    "sendVideo": Message,
    "sendAnimation": Message,
    "sendVoice": Message,
    "sendVideoNote": Message,
    "sendWidget": Message,
    "sendSharedWidget": Message,
    "sendPaidMedia": Message,
    "sendMediaGroup": list[Message],
    "sendLocation": Message,
    "sendVenue": Message,
    "sendContact": Message,
    "sendPoll": Message,
    "sendChecklist": Message,
    "sendDice": Message,
    "sendMessageDraft": Literal[True],
    "sendChatAction": Literal[True],
    "setMessageReaction": Literal[True],
    "getUserProfilePhotos": UserProfilePhotos,
    "getUserProfileAudios": UserProfileAudios,
    "setUserEmojiStatus": Literal[True],
    "getFile": File,
    "banChatMember": Literal[True],
    "unbanChatMember": Literal[True],
    "restrictChatMember": Literal[True],
    "promoteChatMember": Literal[True],
    "setChatAdministratorCustomTitle": Literal[True],
    "setChatMemberTag": Literal[True],
    "banChatSenderChat": Literal[True],
    "unbanChatSenderChat": Literal[True],
    "setChatPermissions": Literal[True],
    "exportChatInviteLink": str,
    "createChatInviteLink": ChatInviteLink,
    "editChatInviteLink": ChatInviteLink,
    "createChatSubscriptionInviteLink": ChatInviteLink,
    "editChatSubscriptionInviteLink": ChatInviteLink,
    "revokeChatInviteLink": ChatInviteLink,
    "approveChatJoinRequest": Literal[True],
    "declineChatJoinRequest": Literal[True],
    "answerChatJoinRequestQuery": Literal[True],
    "sendChatJoinRequestWebApp": Literal[True],
    "setChatPhoto": Literal[True],
    "deleteChatPhoto": Literal[True],
    "setChatTitle": Literal[True],
    "setChatDescription": Literal[True],
    "pinChatMessage": Literal[True],
    "unpinChatMessage": Literal[True],
    "unpinAllChatMessages": Literal[True],
    "leaveChat": Literal[True],
    "getChat": ChatFullInfo,
    "getChatAdministrators": list[ChatMember],
    "getChatMemberCount": int,
    "getChatMember": ChatMember,
    "getChatShareThemeBackdrops": ChatShareThemeBackdrops,
    "getUserPersonalChatMessages": list[Message],
    "setChatStickerSet": Literal[True],
    "deleteChatStickerSet": Literal[True],
    "getForumTopicIconStickers": list[Sticker],
    "createForumTopic": ForumTopic,
    "editForumTopic": Literal[True],
    "closeForumTopic": Literal[True],
    "reopenForumTopic": Literal[True],
    "deleteForumTopic": Literal[True],
    "unpinAllForumTopicMessages": Literal[True],
    "editGeneralForumTopic": Literal[True],
    "closeGeneralForumTopic": Literal[True],
    "reopenGeneralForumTopic": Literal[True],
    "hideGeneralForumTopic": Literal[True],
    "unhideGeneralForumTopic": Literal[True],
    "unpinAllGeneralForumTopicMessages": Literal[True],
    "answerCallbackQuery": Literal[True],
    "answerWidgetQuery": Literal[True],
    "answerGuestQuery": SentGuestMessage,
    "getUserChatBoosts": UserChatBoosts,
    "getBusinessConnection": BusinessConnection,
    "getManagedBotToken": str,
    "replaceManagedBotToken": str,
    "getManagedBotAccessSettings": BotAccessSettings,
    "setManagedBotAccessSettings": Literal[True],
    "setMySettings": Literal[True],
    "setMyCommands": Literal[True],
    "deleteMyCommands": Literal[True],
    "getMyCommands": list[BotCommand],
    "setMyName": Literal[True],
    "getMyName": BotName,
    "setMyDescription": Literal[True],
    "getMyDescription": BotDescription,
    "setMyShortDescription": Literal[True],
    "getMyShortDescription": BotShortDescription,
    "setMyProfilePhoto": Literal[True],
    "removeMyProfilePhoto": Literal[True],
    "setChatMenuButton": Literal[True],
    "getChatMenuButton": MenuButton,
    "setMyDefaultAdministratorRights": Literal[True],
    "getMyDefaultAdministratorRights": ChatAdministratorRights,
    "getAvailableGifts": Gifts,
    "sendGift": Literal[True],
    "giftPremiumSubscription": Literal[True],
    "verifyUser": Literal[True],
    "verifyChat": Literal[True],
    "removeUserVerification": Literal[True],
    "removeChatVerification": Literal[True],
    "readBusinessMessage": Literal[True],
    "deleteBusinessMessages": Literal[True],
    "setBusinessAccountName": Literal[True],
    "setBusinessAccountUsername": Literal[True],
    "setBusinessAccountBio": Literal[True],
    "setBusinessAccountProfilePhoto": Literal[True],
    "removeBusinessAccountProfilePhoto": Literal[True],
    "setBusinessAccountGiftSettings": Literal[True],
    "getBusinessAccountStarBalance": StarAmount,
    "transferBusinessAccountStars": Literal[True],
    "getBusinessAccountGifts": OwnedGifts,
    "getUserGifts": OwnedGifts,
    "getChatGifts": OwnedGifts,
    "getUniqueGift": UniqueGift,
    "convertGiftToStars": Literal[True],
    "upgradeGift": Literal[True],
    "transferGift": Literal[True],
    "deleteBusinessAccountGift": Literal[True],
    "postStory": Story,
    "repostStory": Story,
    "editStory": Story,
    "deleteStory": Literal[True],
    "answerWebAppQuery": SentWebAppMessage,
    "savePreparedInlineMessage": PreparedInlineMessage,
    "savePreparedKeyboardButton": PreparedKeyboardButton,
    "editMessageText": Message | Literal[True],
    "editMessageCaption": Message | Literal[True],
    "editMessageMedia": Message | Literal[True],
    "editMessageLiveLocation": Message | Literal[True],
    "stopMessageLiveLocation": Message | Literal[True],
    "editMessageChecklist": Message,
    "editMessageWidgetData": Literal[True],
    "editSharedWidgetData": Literal[True],
    "editMessageReplyMarkup": Message | Literal[True],
    "stopPoll": Poll,
    "editEphemeralMessageText": Literal[True],
    "editEphemeralMessageMedia": Literal[True],
    "editEphemeralMessageCaption": Literal[True],
    "editEphemeralMessageReplyMarkup": Literal[True],
    "approveSuggestedPost": Literal[True],
    "declineSuggestedPost": Literal[True],
    "deleteMessage": Literal[True],
    "deleteMessages": Literal[True],
    "deleteEphemeralMessage": Literal[True],
    "deleteMessageReaction": Literal[True],
    "deleteAllMessageReactions": Literal[True],
    "sendSticker": Message,
    "getStickerSet": StickerSet,
    "getCustomEmojiStickers": list[Sticker],
    "uploadStickerFile": File,
    "createNewStickerSet": Literal[True],
    "addStickerToSet": Literal[True],
    "setStickerPositionInSet": Literal[True],
    "deleteStickerFromSet": Literal[True],
    "replaceStickerInSet": Literal[True],
    "setStickerEmojiList": Literal[True],
    "setStickerKeywords": Literal[True],
    "setStickerMaskPosition": Literal[True],
    "setStickerSetTitle": Literal[True],
    "setStickerSetThumbnail": Literal[True],
    "setCustomEmojiStickerSetThumbnail": Literal[True],
    "deleteStickerSet": Literal[True],
    "sendRichMessage": Message,
    "sendRichMessageDraft": Literal[True],
    "answerInlineQuery": Literal[True],
    "sendInvoice": Message,
    "createInvoiceLink": str,
    "answerShippingQuery": Literal[True],
    "answerPreCheckoutQuery": Literal[True],
    "getMyStarBalance": StarAmount,
    "getStarTransactions": StarTransactions,
    "refundStarPayment": Literal[True],
    "editUserStarSubscription": Literal[True],
    "setPassportDataErrors": Literal[True],
    "sendGame": Message,
    "setGameScore": Message | Literal[True],
    "getGameHighScores": list[GameHighScore],
}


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
        return await self.call_api(
            "getUpdates",
            offset=offset,
            limit=limit,
            timeout=timeout,
            allowed_updates=allowed_updates,
        )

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
        return await self.call_api(
            "setWebhook",
            url=url,
            certificate=certificate,
            ip_address=ip_address,
            max_connections=max_connections,
            allowed_updates=allowed_updates,
            drop_pending_updates=drop_pending_updates,
            secret_token=secret_token,
        )

    async def delete_webhook(
        self,
        *,
        drop_pending_updates: bool | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deletewebhook"""
        return await self.call_api(
            "deleteWebhook", drop_pending_updates=drop_pending_updates
        )

    async def get_webhook_info(self) -> WebhookInfo:
        """https://core.telegram.org/bots/api#getwebhookinfo"""
        return await self.call_api("getWebhookInfo")

    async def get_me(self) -> BotFullInfo:
        """https://core.telegram.org/bots/api#getme"""
        return await self.call_api("getMe")

    async def log_out(self) -> Literal[True]:
        """https://core.telegram.org/bots/api#logout"""
        return await self.call_api("logOut")

    async def close(self) -> Literal[True]:
        """https://core.telegram.org/bots/api#close"""
        return await self.call_api("close")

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
        return await self.call_api(
            "sendMessage",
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
        )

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
        return await self.call_api(
            "forwardMessage",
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
        )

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
        return await self.call_api(
            "forwardMessages",
            chat_id=chat_id,
            message_thread_id=message_thread_id,
            direct_messages_topic_id=direct_messages_topic_id,
            from_chat_id=from_chat_id,
            message_ids=message_ids,
            disable_notification=disable_notification,
            protect_content=protect_content,
        )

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
        return await self.call_api(
            "copyMessage",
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
        )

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
        return await self.call_api(
            "copyMessages",
            chat_id=chat_id,
            message_thread_id=message_thread_id,
            direct_messages_topic_id=direct_messages_topic_id,
            from_chat_id=from_chat_id,
            message_ids=message_ids,
            disable_notification=disable_notification,
            protect_content=protect_content,
            remove_caption=remove_caption,
        )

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
        return await self.call_api(
            "sendPhoto",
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
        )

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
        return await self.call_api(
            "sendLivePhoto",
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
        )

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
        return await self.call_api(
            "sendAudio",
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
        )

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
        return await self.call_api(
            "sendDocument",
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
        )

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
        return await self.call_api(
            "sendVideo",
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
        )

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
        return await self.call_api(
            "sendAnimation",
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
        )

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
        return await self.call_api(
            "sendVoice",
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
        )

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
        return await self.call_api(
            "sendVideoNote",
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
        )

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
        return await self.call_api(
            "sendWidget",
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
        )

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
        return await self.call_api(
            "sendSharedWidget",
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
        )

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
        return await self.call_api(
            "sendPaidMedia",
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
        )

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
        return await self.call_api(
            "sendMediaGroup",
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
        )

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
        return await self.call_api(
            "sendLocation",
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
        )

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
        return await self.call_api(
            "sendVenue",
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
        )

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
        return await self.call_api(
            "sendContact",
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
        )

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
        return await self.call_api(
            "sendPoll",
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
        )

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
        return await self.call_api(
            "sendChecklist",
            business_connection_id=business_connection_id,
            chat_id=chat_id,
            checklist=checklist,
            disable_notification=disable_notification,
            protect_content=protect_content,
            message_effect_id=message_effect_id,
            reply_parameters=reply_parameters,
            reply_markup=reply_markup,
        )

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
        return await self.call_api(
            "sendDice",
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
        )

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
        return await self.call_api(
            "sendMessageDraft",
            chat_id=chat_id,
            message_thread_id=message_thread_id,
            draft_id=draft_id,
            text=text,
            parse_mode=parse_mode,
            entities=entities,
            can_stop=can_stop,
            keep_on_stop=keep_on_stop,
        )

    async def send_chat_action(
        self,
        *,
        business_connection_id: str | None = None,
        chat_id: int | str,
        message_thread_id: int | None = None,
        action: ChatActionType,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#sendchataction"""
        return await self.call_api(
            "sendChatAction",
            business_connection_id=business_connection_id,
            chat_id=chat_id,
            message_thread_id=message_thread_id,
            action=action,
        )

    async def set_message_reaction(
        self,
        *,
        chat_id: int | str,
        message_id: int,
        reaction: list[ReactionType] | None = None,
        is_big: bool | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setmessagereaction"""
        return await self.call_api(
            "setMessageReaction",
            chat_id=chat_id,
            message_id=message_id,
            reaction=reaction,
            is_big=is_big,
        )

    async def get_user_profile_photos(
        self,
        *,
        user_id: int,
        offset: int | None = None,
        limit: int | None = None,
    ) -> UserProfilePhotos:
        """https://core.telegram.org/bots/api#getuserprofilephotos"""
        return await self.call_api(
            "getUserProfilePhotos", user_id=user_id, offset=offset, limit=limit
        )

    async def get_user_profile_audios(
        self,
        *,
        user_id: int,
        offset: int | None = None,
        limit: int | None = None,
    ) -> UserProfileAudios:
        """https://core.telegram.org/bots/api#getuserprofileaudios"""
        return await self.call_api(
            "getUserProfileAudios", user_id=user_id, offset=offset, limit=limit
        )

    async def set_user_emoji_status(
        self,
        *,
        user_id: int,
        emoji_status_custom_emoji_id: str | None = None,
        emoji_status_expiration_date: int | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setuseremojistatus"""
        return await self.call_api(
            "setUserEmojiStatus",
            user_id=user_id,
            emoji_status_custom_emoji_id=emoji_status_custom_emoji_id,
            emoji_status_expiration_date=emoji_status_expiration_date,
        )

    async def get_file(
        self,
        *,
        file_id: str,
    ) -> File:
        """https://core.telegram.org/bots/api#getfile"""
        return await self.call_api("getFile", file_id=file_id)

    async def ban_chat_member(
        self,
        *,
        chat_id: int | str,
        user_id: int,
        until_date: int | None = None,
        revoke_messages: bool | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#banchatmember"""
        return await self.call_api(
            "banChatMember",
            chat_id=chat_id,
            user_id=user_id,
            until_date=until_date,
            revoke_messages=revoke_messages,
        )

    async def unban_chat_member(
        self,
        *,
        chat_id: int | str,
        user_id: int,
        only_if_banned: bool | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#unbanchatmember"""
        return await self.call_api(
            "unbanChatMember",
            chat_id=chat_id,
            user_id=user_id,
            only_if_banned=only_if_banned,
        )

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
        return await self.call_api(
            "restrictChatMember",
            chat_id=chat_id,
            user_id=user_id,
            permissions=permissions,
            use_independent_chat_permissions=use_independent_chat_permissions,
            until_date=until_date,
        )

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
        return await self.call_api(
            "promoteChatMember",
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
        )

    async def set_chat_administrator_custom_title(
        self,
        *,
        chat_id: int | str,
        user_id: int,
        custom_title: str,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setchatadministratorcustomtitle"""
        return await self.call_api(
            "setChatAdministratorCustomTitle",
            chat_id=chat_id,
            user_id=user_id,
            custom_title=custom_title,
        )

    async def set_chat_member_tag(
        self,
        *,
        chat_id: int | str,
        user_id: int,
        tag: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setchatmembertag"""
        return await self.call_api(
            "setChatMemberTag", chat_id=chat_id, user_id=user_id, tag=tag
        )

    async def ban_chat_sender_chat(
        self,
        *,
        chat_id: int | str,
        sender_chat_id: int,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#banchatsenderchat"""
        return await self.call_api(
            "banChatSenderChat", chat_id=chat_id, sender_chat_id=sender_chat_id
        )

    async def unban_chat_sender_chat(
        self,
        *,
        chat_id: int | str,
        sender_chat_id: int,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#unbanchatsenderchat"""
        return await self.call_api(
            "unbanChatSenderChat", chat_id=chat_id, sender_chat_id=sender_chat_id
        )

    async def set_chat_permissions(
        self,
        *,
        chat_id: int | str,
        permissions: ChatPermissions,
        use_independent_chat_permissions: bool | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setchatpermissions"""
        return await self.call_api(
            "setChatPermissions",
            chat_id=chat_id,
            permissions=permissions,
            use_independent_chat_permissions=use_independent_chat_permissions,
        )

    async def export_chat_invite_link(
        self,
        *,
        chat_id: int | str,
    ) -> str:
        """https://core.telegram.org/bots/api#exportchatinvitelink"""
        return await self.call_api("exportChatInviteLink", chat_id=chat_id)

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
        return await self.call_api(
            "createChatInviteLink",
            chat_id=chat_id,
            name=name,
            expire_date=expire_date,
            member_limit=member_limit,
            creates_join_request=creates_join_request,
        )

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
        return await self.call_api(
            "editChatInviteLink",
            chat_id=chat_id,
            invite_link=invite_link,
            name=name,
            expire_date=expire_date,
            member_limit=member_limit,
            creates_join_request=creates_join_request,
        )

    async def create_chat_subscription_invite_link(
        self,
        *,
        chat_id: int | str,
        name: str | None = None,
        subscription_period: int,
        subscription_price: int,
    ) -> ChatInviteLink:
        """https://core.telegram.org/bots/api#createchatsubscriptioninvitelink"""
        return await self.call_api(
            "createChatSubscriptionInviteLink",
            chat_id=chat_id,
            name=name,
            subscription_period=subscription_period,
            subscription_price=subscription_price,
        )

    async def edit_chat_subscription_invite_link(
        self,
        *,
        chat_id: int | str,
        invite_link: str,
        name: str | None = None,
    ) -> ChatInviteLink:
        """https://core.telegram.org/bots/api#editchatsubscriptioninvitelink"""
        return await self.call_api(
            "editChatSubscriptionInviteLink",
            chat_id=chat_id,
            invite_link=invite_link,
            name=name,
        )

    async def revoke_chat_invite_link(
        self,
        *,
        chat_id: int | str,
        invite_link: str,
    ) -> ChatInviteLink:
        """https://core.telegram.org/bots/api#revokechatinvitelink"""
        return await self.call_api(
            "revokeChatInviteLink", chat_id=chat_id, invite_link=invite_link
        )

    async def approve_chat_join_request(
        self,
        *,
        chat_id: int | str,
        user_id: int,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#approvechatjoinrequest"""
        return await self.call_api(
            "approveChatJoinRequest", chat_id=chat_id, user_id=user_id
        )

    async def decline_chat_join_request(
        self,
        *,
        chat_id: int | str,
        user_id: int,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#declinechatjoinrequest"""
        return await self.call_api(
            "declineChatJoinRequest", chat_id=chat_id, user_id=user_id
        )

    async def answer_chat_join_request_query(
        self,
        *,
        chat_join_request_query_id: str,
        result: Literal["approve", "decline", "queue"],
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#answerchatjoinrequestquery"""
        return await self.call_api(
            "answerChatJoinRequestQuery",
            chat_join_request_query_id=chat_join_request_query_id,
            result=result,
        )

    async def send_chat_join_request_web_app(
        self,
        *,
        chat_join_request_query_id: str,
        web_app_url: str,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#sendchatjoinrequestwebapp"""
        return await self.call_api(
            "sendChatJoinRequestWebApp",
            chat_join_request_query_id=chat_join_request_query_id,
            web_app_url=web_app_url,
        )

    async def set_chat_photo(
        self,
        *,
        chat_id: int | str,
        photo: InputFile,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setchatphoto"""
        return await self.call_api("setChatPhoto", chat_id=chat_id, photo=photo)

    async def delete_chat_photo(
        self,
        *,
        chat_id: int | str,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deletechatphoto"""
        return await self.call_api("deleteChatPhoto", chat_id=chat_id)

    async def set_chat_title(
        self,
        *,
        chat_id: int | str,
        title: str,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setchattitle"""
        return await self.call_api("setChatTitle", chat_id=chat_id, title=title)

    async def set_chat_description(
        self,
        *,
        chat_id: int | str,
        description: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setchatdescription"""
        return await self.call_api(
            "setChatDescription", chat_id=chat_id, description=description
        )

    async def pin_chat_message(
        self,
        *,
        business_connection_id: str | None = None,
        chat_id: int | str,
        message_id: int,
        disable_notification: bool | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#pinchatmessage"""
        return await self.call_api(
            "pinChatMessage",
            business_connection_id=business_connection_id,
            chat_id=chat_id,
            message_id=message_id,
            disable_notification=disable_notification,
        )

    async def unpin_chat_message(
        self,
        *,
        business_connection_id: str | None = None,
        chat_id: int | str,
        message_id: int | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#unpinchatmessage"""
        return await self.call_api(
            "unpinChatMessage",
            business_connection_id=business_connection_id,
            chat_id=chat_id,
            message_id=message_id,
        )

    async def unpin_all_chat_messages(
        self,
        *,
        chat_id: int | str,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#unpinallchatmessages"""
        return await self.call_api("unpinAllChatMessages", chat_id=chat_id)

    async def leave_chat(
        self,
        *,
        chat_id: int | str,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#leavechat"""
        return await self.call_api("leaveChat", chat_id=chat_id)

    async def get_chat(
        self,
        *,
        chat_id: int | str,
    ) -> ChatFullInfo:
        """https://core.telegram.org/bots/api#getchat"""
        return await self.call_api("getChat", chat_id=chat_id)

    async def get_chat_administrators(
        self,
        *,
        chat_id: int | str,
        return_bots: bool | None = None,
    ) -> list[ChatMember]:
        """https://core.telegram.org/bots/api#getchatadministrators"""
        return await self.call_api(
            "getChatAdministrators", chat_id=chat_id, return_bots=return_bots
        )

    async def get_chat_member_count(
        self,
        *,
        chat_id: int | str,
    ) -> int:
        """https://core.telegram.org/bots/api#getchatmembercount"""
        return await self.call_api("getChatMemberCount", chat_id=chat_id)

    async def get_chat_member(
        self,
        *,
        chat_id: int | str,
        user_id: int,
    ) -> ChatMember:
        """https://core.telegram.org/bots/api#getchatmember"""
        return await self.call_api("getChatMember", chat_id=chat_id, user_id=user_id)

    async def get_chat_share_theme_backdrops(self) -> ChatShareThemeBackdrops:
        """https://core.telegram.org/bots/api#getchatsharethemebackdrops"""
        return await self.call_api("getChatShareThemeBackdrops")

    async def get_user_personal_chat_messages(
        self,
        *,
        user_id: int,
        limit: int,
    ) -> list[Message]:
        """https://core.telegram.org/bots/api#getuserpersonalchatmessages"""
        return await self.call_api(
            "getUserPersonalChatMessages", user_id=user_id, limit=limit
        )

    async def set_chat_sticker_set(
        self,
        *,
        chat_id: int | str,
        sticker_set_name: str,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setchatstickerset"""
        return await self.call_api(
            "setChatStickerSet", chat_id=chat_id, sticker_set_name=sticker_set_name
        )

    async def delete_chat_sticker_set(
        self,
        *,
        chat_id: int | str,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deletechatstickerset"""
        return await self.call_api("deleteChatStickerSet", chat_id=chat_id)

    async def get_forum_topic_icon_stickers(self) -> list[Sticker]:
        """https://core.telegram.org/bots/api#getforumtopiciconstickers"""
        return await self.call_api("getForumTopicIconStickers")

    async def create_forum_topic(
        self,
        *,
        chat_id: int | str,
        name: str,
        icon_color: int | None = None,
        icon_custom_emoji_id: str | None = None,
    ) -> ForumTopic:
        """https://core.telegram.org/bots/api#createforumtopic"""
        return await self.call_api(
            "createForumTopic",
            chat_id=chat_id,
            name=name,
            icon_color=icon_color,
            icon_custom_emoji_id=icon_custom_emoji_id,
        )

    async def edit_forum_topic(
        self,
        *,
        chat_id: int | str,
        message_thread_id: int,
        name: str | None = None,
        icon_custom_emoji_id: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#editforumtopic"""
        return await self.call_api(
            "editForumTopic",
            chat_id=chat_id,
            message_thread_id=message_thread_id,
            name=name,
            icon_custom_emoji_id=icon_custom_emoji_id,
        )

    async def close_forum_topic(
        self,
        *,
        chat_id: int | str,
        message_thread_id: int,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#closeforumtopic"""
        return await self.call_api(
            "closeForumTopic", chat_id=chat_id, message_thread_id=message_thread_id
        )

    async def reopen_forum_topic(
        self,
        *,
        chat_id: int | str,
        message_thread_id: int,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#reopenforumtopic"""
        return await self.call_api(
            "reopenForumTopic", chat_id=chat_id, message_thread_id=message_thread_id
        )

    async def delete_forum_topic(
        self,
        *,
        chat_id: int | str,
        message_thread_id: int,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deleteforumtopic"""
        return await self.call_api(
            "deleteForumTopic", chat_id=chat_id, message_thread_id=message_thread_id
        )

    async def unpin_all_forum_topic_messages(
        self,
        *,
        chat_id: int | str,
        message_thread_id: int,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#unpinallforumtopicmessages"""
        return await self.call_api(
            "unpinAllForumTopicMessages",
            chat_id=chat_id,
            message_thread_id=message_thread_id,
        )

    async def edit_general_forum_topic(
        self,
        *,
        chat_id: int | str,
        name: str,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#editgeneralforumtopic"""
        return await self.call_api("editGeneralForumTopic", chat_id=chat_id, name=name)

    async def close_general_forum_topic(
        self,
        *,
        chat_id: int | str,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#closegeneralforumtopic"""
        return await self.call_api("closeGeneralForumTopic", chat_id=chat_id)

    async def reopen_general_forum_topic(
        self,
        *,
        chat_id: int | str,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#reopengeneralforumtopic"""
        return await self.call_api("reopenGeneralForumTopic", chat_id=chat_id)

    async def hide_general_forum_topic(
        self,
        *,
        chat_id: int | str,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#hidegeneralforumtopic"""
        return await self.call_api("hideGeneralForumTopic", chat_id=chat_id)

    async def unhide_general_forum_topic(
        self,
        *,
        chat_id: int | str,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#unhidegeneralforumtopic"""
        return await self.call_api("unhideGeneralForumTopic", chat_id=chat_id)

    async def unpin_all_general_forum_topic_messages(
        self,
        *,
        chat_id: int | str,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#unpinallgeneralforumtopicmessages"""
        return await self.call_api("unpinAllGeneralForumTopicMessages", chat_id=chat_id)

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
        return await self.call_api(
            "answerCallbackQuery",
            callback_query_id=callback_query_id,
            text=text,
            show_alert=show_alert,
            url=url,
            cache_time=cache_time,
        )

    async def answer_widget_query(
        self,
        *,
        widget_query_id: str,
        data: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#answerwidgetquery"""
        return await self.call_api(
            "answerWidgetQuery", widget_query_id=widget_query_id, data=data
        )

    async def answer_guest_query(
        self,
        *,
        guest_query_id: str,
        result: InlineQueryResult,
    ) -> SentGuestMessage:
        """https://core.telegram.org/bots/api#answerguestquery"""
        return await self.call_api(
            "answerGuestQuery", guest_query_id=guest_query_id, result=result
        )

    async def get_user_chat_boosts(
        self,
        *,
        chat_id: int | str,
        user_id: int,
    ) -> UserChatBoosts:
        """https://core.telegram.org/bots/api#getuserchatboosts"""
        return await self.call_api(
            "getUserChatBoosts", chat_id=chat_id, user_id=user_id
        )

    async def get_business_connection(
        self,
        *,
        business_connection_id: str,
    ) -> BusinessConnection:
        """https://core.telegram.org/bots/api#getbusinessconnection"""
        return await self.call_api(
            "getBusinessConnection", business_connection_id=business_connection_id
        )

    async def get_managed_bot_token(
        self,
        *,
        user_id: int,
    ) -> str:
        """https://core.telegram.org/bots/api#getmanagedbottoken"""
        return await self.call_api("getManagedBotToken", user_id=user_id)

    async def replace_managed_bot_token(
        self,
        *,
        user_id: int,
    ) -> str:
        """https://core.telegram.org/bots/api#replacemanagedbottoken"""
        return await self.call_api("replaceManagedBotToken", user_id=user_id)

    async def get_managed_bot_access_settings(
        self,
        *,
        user_id: int,
    ) -> BotAccessSettings:
        """https://core.telegram.org/bots/api#getmanagedbotaccesssettings"""
        return await self.call_api("getManagedBotAccessSettings", user_id=user_id)

    async def set_managed_bot_access_settings(
        self,
        *,
        user_id: int,
        is_access_restricted: bool,
        added_user_ids: list[int] | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setmanagedbotaccesssettings"""
        return await self.call_api(
            "setManagedBotAccessSettings",
            user_id=user_id,
            is_access_restricted=is_access_restricted,
            added_user_ids=added_user_ids,
        )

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
        return await self.call_api(
            "setMySettings",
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
        )

    async def set_my_commands(
        self,
        *,
        commands: list[BotCommand],
        scope: BotCommandScope | None = None,
        language_code: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setmycommands"""
        return await self.call_api(
            "setMyCommands", commands=commands, scope=scope, language_code=language_code
        )

    async def delete_my_commands(
        self,
        *,
        scope: BotCommandScope | None = None,
        language_code: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deletemycommands"""
        return await self.call_api(
            "deleteMyCommands", scope=scope, language_code=language_code
        )

    async def get_my_commands(
        self,
        *,
        scope: BotCommandScope | None = None,
        language_code: str | None = None,
    ) -> list[BotCommand]:
        """https://core.telegram.org/bots/api#getmycommands"""
        return await self.call_api(
            "getMyCommands", scope=scope, language_code=language_code
        )

    async def set_my_name(
        self,
        *,
        name: str | None = None,
        language_code: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setmyname"""
        return await self.call_api("setMyName", name=name, language_code=language_code)

    async def get_my_name(
        self,
        *,
        language_code: str | None = None,
    ) -> BotName:
        """https://core.telegram.org/bots/api#getmyname"""
        return await self.call_api("getMyName", language_code=language_code)

    async def set_my_description(
        self,
        *,
        description: str | None = None,
        language_code: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setmydescription"""
        return await self.call_api(
            "setMyDescription", description=description, language_code=language_code
        )

    async def get_my_description(
        self,
        *,
        language_code: str | None = None,
    ) -> BotDescription:
        """https://core.telegram.org/bots/api#getmydescription"""
        return await self.call_api("getMyDescription", language_code=language_code)

    async def set_my_short_description(
        self,
        *,
        short_description: str | None = None,
        language_code: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setmyshortdescription"""
        return await self.call_api(
            "setMyShortDescription",
            short_description=short_description,
            language_code=language_code,
        )

    async def get_my_short_description(
        self,
        *,
        language_code: str | None = None,
    ) -> BotShortDescription:
        """https://core.telegram.org/bots/api#getmyshortdescription"""
        return await self.call_api("getMyShortDescription", language_code=language_code)

    async def set_my_profile_photo(
        self,
        *,
        photo: InputProfilePhoto,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setmyprofilephoto"""
        return await self.call_api("setMyProfilePhoto", photo=photo)

    async def remove_my_profile_photo(self) -> Literal[True]:
        """https://core.telegram.org/bots/api#removemyprofilephoto"""
        return await self.call_api("removeMyProfilePhoto")

    async def set_chat_menu_button(
        self,
        *,
        chat_id: int | None = None,
        menu_button: MenuButton | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setchatmenubutton"""
        return await self.call_api(
            "setChatMenuButton", chat_id=chat_id, menu_button=menu_button
        )

    async def get_chat_menu_button(
        self,
        *,
        chat_id: int | None = None,
    ) -> MenuButton:
        """https://core.telegram.org/bots/api#getchatmenubutton"""
        return await self.call_api("getChatMenuButton", chat_id=chat_id)

    async def set_my_default_administrator_rights(
        self,
        *,
        rights: ChatAdministratorRights | None = None,
        for_channels: bool | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setmydefaultadministratorrights"""
        return await self.call_api(
            "setMyDefaultAdministratorRights", rights=rights, for_channels=for_channels
        )

    async def get_my_default_administrator_rights(
        self,
        *,
        for_channels: bool | None = None,
    ) -> ChatAdministratorRights:
        """https://core.telegram.org/bots/api#getmydefaultadministratorrights"""
        return await self.call_api(
            "getMyDefaultAdministratorRights", for_channels=for_channels
        )

    async def get_available_gifts(self) -> Gifts:
        """https://core.telegram.org/bots/api#getavailablegifts"""
        return await self.call_api("getAvailableGifts")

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
        return await self.call_api(
            "sendGift",
            user_id=user_id,
            chat_id=chat_id,
            gift_id=gift_id,
            pay_for_upgrade=pay_for_upgrade,
            text=text,
            text_parse_mode=text_parse_mode,
            text_entities=text_entities,
        )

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
        return await self.call_api(
            "giftPremiumSubscription",
            user_id=user_id,
            month_count=month_count,
            star_count=star_count,
            text=text,
            text_parse_mode=text_parse_mode,
            text_entities=text_entities,
        )

    async def verify_user(
        self,
        *,
        user_id: int,
        custom_description: str | None = None,
        custom_description_parse_mode: ParseMode | None = None,
        custom_description_entities: list[MessageEntity] | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#verifyuser"""
        return await self.call_api(
            "verifyUser",
            user_id=user_id,
            custom_description=custom_description,
            custom_description_parse_mode=custom_description_parse_mode,
            custom_description_entities=custom_description_entities,
        )

    async def verify_chat(
        self,
        *,
        chat_id: int | str,
        custom_description: str | None = None,
        custom_description_parse_mode: ParseMode | None = None,
        custom_description_entities: list[MessageEntity] | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#verifychat"""
        return await self.call_api(
            "verifyChat",
            chat_id=chat_id,
            custom_description=custom_description,
            custom_description_parse_mode=custom_description_parse_mode,
            custom_description_entities=custom_description_entities,
        )

    async def remove_user_verification(
        self,
        *,
        user_id: int,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#removeuserverification"""
        return await self.call_api("removeUserVerification", user_id=user_id)

    async def remove_chat_verification(
        self,
        *,
        chat_id: int | str,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#removechatverification"""
        return await self.call_api("removeChatVerification", chat_id=chat_id)

    async def read_business_message(
        self,
        *,
        business_connection_id: str,
        chat_id: int,
        message_id: int,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#readbusinessmessage"""
        return await self.call_api(
            "readBusinessMessage",
            business_connection_id=business_connection_id,
            chat_id=chat_id,
            message_id=message_id,
        )

    async def delete_business_messages(
        self,
        *,
        business_connection_id: str,
        message_ids: list[int],
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deletebusinessmessages"""
        return await self.call_api(
            "deleteBusinessMessages",
            business_connection_id=business_connection_id,
            message_ids=message_ids,
        )

    async def set_business_account_name(
        self,
        *,
        business_connection_id: str,
        first_name: str,
        last_name: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setbusinessaccountname"""
        return await self.call_api(
            "setBusinessAccountName",
            business_connection_id=business_connection_id,
            first_name=first_name,
            last_name=last_name,
        )

    async def set_business_account_username(
        self,
        *,
        business_connection_id: str,
        username: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setbusinessaccountusername"""
        return await self.call_api(
            "setBusinessAccountUsername",
            business_connection_id=business_connection_id,
            username=username,
        )

    async def set_business_account_bio(
        self,
        *,
        business_connection_id: str,
        bio: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setbusinessaccountbio"""
        return await self.call_api(
            "setBusinessAccountBio",
            business_connection_id=business_connection_id,
            bio=bio,
        )

    async def set_business_account_profile_photo(
        self,
        *,
        business_connection_id: str,
        photo: InputProfilePhoto,
        is_public: bool | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setbusinessaccountprofilephoto"""
        return await self.call_api(
            "setBusinessAccountProfilePhoto",
            business_connection_id=business_connection_id,
            photo=photo,
            is_public=is_public,
        )

    async def remove_business_account_profile_photo(
        self,
        *,
        business_connection_id: str,
        is_public: bool | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#removebusinessaccountprofilephoto"""
        return await self.call_api(
            "removeBusinessAccountProfilePhoto",
            business_connection_id=business_connection_id,
            is_public=is_public,
        )

    async def set_business_account_gift_settings(
        self,
        *,
        business_connection_id: str,
        show_gift_button: bool,
        accepted_gift_types: AcceptedGiftTypes,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setbusinessaccountgiftsettings"""
        return await self.call_api(
            "setBusinessAccountGiftSettings",
            business_connection_id=business_connection_id,
            show_gift_button=show_gift_button,
            accepted_gift_types=accepted_gift_types,
        )

    async def get_business_account_star_balance(
        self,
        *,
        business_connection_id: str,
    ) -> StarAmount:
        """https://core.telegram.org/bots/api#getbusinessaccountstarbalance"""
        return await self.call_api(
            "getBusinessAccountStarBalance",
            business_connection_id=business_connection_id,
        )

    async def transfer_business_account_stars(
        self,
        *,
        business_connection_id: str,
        star_count: int,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#transferbusinessaccountstars"""
        return await self.call_api(
            "transferBusinessAccountStars",
            business_connection_id=business_connection_id,
            star_count=star_count,
        )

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
        return await self.call_api(
            "getBusinessAccountGifts",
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
        )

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
        return await self.call_api(
            "getUserGifts",
            user_id=user_id,
            exclude_unlimited=exclude_unlimited,
            exclude_limited_upgradable=exclude_limited_upgradable,
            exclude_limited_non_upgradable=exclude_limited_non_upgradable,
            exclude_from_blockchain=exclude_from_blockchain,
            exclude_unique=exclude_unique,
            sort_by_price=sort_by_price,
            offset=offset,
            limit=limit,
        )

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
        return await self.call_api(
            "getChatGifts",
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
        )

    async def get_unique_gift(
        self,
        *,
        name: str,
    ) -> UniqueGift:
        """https://core.telegram.org/bots/api#getuniquegift"""
        return await self.call_api("getUniqueGift", name=name)

    async def convert_gift_to_stars(
        self,
        *,
        business_connection_id: str,
        owned_gift_id: str,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#convertgifttostars"""
        return await self.call_api(
            "convertGiftToStars",
            business_connection_id=business_connection_id,
            owned_gift_id=owned_gift_id,
        )

    async def upgrade_gift(
        self,
        *,
        business_connection_id: str,
        owned_gift_id: str,
        keep_original_details: bool | None = None,
        star_count: int | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#upgradegift"""
        return await self.call_api(
            "upgradeGift",
            business_connection_id=business_connection_id,
            owned_gift_id=owned_gift_id,
            keep_original_details=keep_original_details,
            star_count=star_count,
        )

    async def transfer_gift(
        self,
        *,
        business_connection_id: str,
        owned_gift_id: str,
        new_owner_chat_id: int,
        star_count: int | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#transfergift"""
        return await self.call_api(
            "transferGift",
            business_connection_id=business_connection_id,
            owned_gift_id=owned_gift_id,
            new_owner_chat_id=new_owner_chat_id,
            star_count=star_count,
        )

    async def delete_business_account_gift(
        self,
        *,
        business_connection_id: str,
        owned_gift_id: str,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deletebusinessaccountgift"""
        return await self.call_api(
            "deleteBusinessAccountGift",
            business_connection_id=business_connection_id,
            owned_gift_id=owned_gift_id,
        )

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
        return await self.call_api(
            "postStory",
            business_connection_id=business_connection_id,
            content=content,
            active_period=active_period,
            caption=caption,
            parse_mode=parse_mode,
            caption_entities=caption_entities,
            areas=areas,
            post_to_chat_page=post_to_chat_page,
            protect_content=protect_content,
        )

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
        return await self.call_api(
            "repostStory",
            business_connection_id=business_connection_id,
            from_chat_id=from_chat_id,
            from_story_id=from_story_id,
            active_period=active_period,
            post_to_chat_page=post_to_chat_page,
            protect_content=protect_content,
        )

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
        return await self.call_api(
            "editStory",
            business_connection_id=business_connection_id,
            story_id=story_id,
            content=content,
            caption=caption,
            parse_mode=parse_mode,
            caption_entities=caption_entities,
            areas=areas,
        )

    async def delete_story(
        self,
        *,
        business_connection_id: str,
        story_id: int,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deletestory"""
        return await self.call_api(
            "deleteStory",
            business_connection_id=business_connection_id,
            story_id=story_id,
        )

    async def answer_web_app_query(
        self,
        *,
        web_app_query_id: str,
        result: InlineQueryResult,
    ) -> SentWebAppMessage:
        """https://core.telegram.org/bots/api#answerwebappquery"""
        return await self.call_api(
            "answerWebAppQuery", web_app_query_id=web_app_query_id, result=result
        )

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
        return await self.call_api(
            "savePreparedInlineMessage",
            user_id=user_id,
            result=result,
            allow_user_chats=allow_user_chats,
            allow_bot_chats=allow_bot_chats,
            allow_group_chats=allow_group_chats,
            allow_channel_chats=allow_channel_chats,
        )

    async def save_prepared_keyboard_button(
        self,
        *,
        user_id: int,
        button: KeyboardButton,
    ) -> PreparedKeyboardButton:
        """https://core.telegram.org/bots/api#savepreparedkeyboardbutton"""
        return await self.call_api(
            "savePreparedKeyboardButton", user_id=user_id, button=button
        )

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
        return await self.call_api(
            "editMessageText",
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
        )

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
        return await self.call_api(
            "editMessageCaption",
            business_connection_id=business_connection_id,
            chat_id=chat_id,
            message_id=message_id,
            inline_message_id=inline_message_id,
            caption=caption,
            parse_mode=parse_mode,
            caption_entities=caption_entities,
            show_caption_above_media=show_caption_above_media,
            reply_markup=reply_markup,
        )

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
        return await self.call_api(
            "editMessageMedia",
            business_connection_id=business_connection_id,
            chat_id=chat_id,
            message_id=message_id,
            inline_message_id=inline_message_id,
            media=media,
            reply_markup=reply_markup,
        )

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
        return await self.call_api(
            "editMessageLiveLocation",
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
        )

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
        return await self.call_api(
            "stopMessageLiveLocation",
            business_connection_id=business_connection_id,
            chat_id=chat_id,
            message_id=message_id,
            inline_message_id=inline_message_id,
            reply_markup=reply_markup,
        )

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
        return await self.call_api(
            "editMessageChecklist",
            business_connection_id=business_connection_id,
            chat_id=chat_id,
            message_id=message_id,
            checklist=checklist,
            reply_markup=reply_markup,
        )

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
        return await self.call_api(
            "editMessageWidgetData",
            chat_id=chat_id,
            message_id=message_id,
            inline_message_id=inline_message_id,
            public_data=public_data,
            chat_data=chat_data,
        )

    async def edit_shared_widget_data(
        self,
        *,
        widget_id: str,
        public_data: str,
        cache_time: int | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#editsharedwidgetdata"""
        return await self.call_api(
            "editSharedWidgetData",
            widget_id=widget_id,
            public_data=public_data,
            cache_time=cache_time,
        )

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
        return await self.call_api(
            "editMessageReplyMarkup",
            business_connection_id=business_connection_id,
            chat_id=chat_id,
            message_id=message_id,
            inline_message_id=inline_message_id,
            reply_markup=reply_markup,
        )

    async def stop_poll(
        self,
        *,
        business_connection_id: str | None = None,
        chat_id: int | str,
        message_id: int,
        reply_markup: InlineKeyboardMarkup | None = None,
    ) -> Poll:
        """https://core.telegram.org/bots/api#stoppoll"""
        return await self.call_api(
            "stopPoll",
            business_connection_id=business_connection_id,
            chat_id=chat_id,
            message_id=message_id,
            reply_markup=reply_markup,
        )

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
        return await self.call_api(
            "editEphemeralMessageText",
            chat_id=chat_id,
            receiver_user_id=receiver_user_id,
            ephemeral_message_id=ephemeral_message_id,
            text=text,
            parse_mode=parse_mode,
            entities=entities,
            rich_message=rich_message,
            link_preview_options=link_preview_options,
            reply_markup=reply_markup,
        )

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
        return await self.call_api(
            "editEphemeralMessageMedia",
            chat_id=chat_id,
            receiver_user_id=receiver_user_id,
            ephemeral_message_id=ephemeral_message_id,
            media=media,
            reply_markup=reply_markup,
        )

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
        return await self.call_api(
            "editEphemeralMessageCaption",
            chat_id=chat_id,
            receiver_user_id=receiver_user_id,
            ephemeral_message_id=ephemeral_message_id,
            caption=caption,
            parse_mode=parse_mode,
            caption_entities=caption_entities,
            show_caption_above_media=show_caption_above_media,
            reply_markup=reply_markup,
        )

    async def edit_ephemeral_message_reply_markup(
        self,
        *,
        chat_id: int | str,
        receiver_user_id: int,
        ephemeral_message_id: int,
        reply_markup: InlineKeyboardMarkup | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#editephemeralmessagereplymarkup"""
        return await self.call_api(
            "editEphemeralMessageReplyMarkup",
            chat_id=chat_id,
            receiver_user_id=receiver_user_id,
            ephemeral_message_id=ephemeral_message_id,
            reply_markup=reply_markup,
        )

    async def approve_suggested_post(
        self,
        *,
        chat_id: int,
        message_id: int,
        send_date: int | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#approvesuggestedpost"""
        return await self.call_api(
            "approveSuggestedPost",
            chat_id=chat_id,
            message_id=message_id,
            send_date=send_date,
        )

    async def decline_suggested_post(
        self,
        *,
        chat_id: int,
        message_id: int,
        comment: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#declinesuggestedpost"""
        return await self.call_api(
            "declineSuggestedPost",
            chat_id=chat_id,
            message_id=message_id,
            comment=comment,
        )

    async def delete_message(
        self,
        *,
        chat_id: int | str,
        message_id: int,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deletemessage"""
        return await self.call_api(
            "deleteMessage", chat_id=chat_id, message_id=message_id
        )

    async def delete_messages(
        self,
        *,
        chat_id: int | str,
        message_ids: list[int],
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deletemessages"""
        return await self.call_api(
            "deleteMessages", chat_id=chat_id, message_ids=message_ids
        )

    async def delete_ephemeral_message(
        self,
        *,
        chat_id: int | str,
        receiver_user_id: int,
        ephemeral_message_id: int,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deleteephemeralmessage"""
        return await self.call_api(
            "deleteEphemeralMessage",
            chat_id=chat_id,
            receiver_user_id=receiver_user_id,
            ephemeral_message_id=ephemeral_message_id,
        )

    async def delete_message_reaction(
        self,
        *,
        chat_id: int | str,
        message_id: int,
        user_id: int | None = None,
        actor_chat_id: int | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deletemessagereaction"""
        return await self.call_api(
            "deleteMessageReaction",
            chat_id=chat_id,
            message_id=message_id,
            user_id=user_id,
            actor_chat_id=actor_chat_id,
        )

    async def delete_all_message_reactions(
        self,
        *,
        chat_id: int | str,
        user_id: int | None = None,
        actor_chat_id: int | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deleteallmessagereactions"""
        return await self.call_api(
            "deleteAllMessageReactions",
            chat_id=chat_id,
            user_id=user_id,
            actor_chat_id=actor_chat_id,
        )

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
        return await self.call_api(
            "sendSticker",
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
        )

    async def get_sticker_set(
        self,
        *,
        name: str,
    ) -> StickerSet:
        """https://core.telegram.org/bots/api#getstickerset"""
        return await self.call_api("getStickerSet", name=name)

    async def get_custom_emoji_stickers(
        self,
        *,
        custom_emoji_ids: list[str],
    ) -> list[Sticker]:
        """https://core.telegram.org/bots/api#getcustomemojistickers"""
        return await self.call_api(
            "getCustomEmojiStickers", custom_emoji_ids=custom_emoji_ids
        )

    async def upload_sticker_file(
        self,
        *,
        user_id: int,
        sticker: InputFile,
        sticker_format: Literal["static", "animated", "video"],
    ) -> File:
        """https://core.telegram.org/bots/api#uploadstickerfile"""
        return await self.call_api(
            "uploadStickerFile",
            user_id=user_id,
            sticker=sticker,
            sticker_format=sticker_format,
        )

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
        return await self.call_api(
            "createNewStickerSet",
            user_id=user_id,
            name=name,
            title=title,
            stickers=stickers,
            sticker_type=sticker_type,
            needs_repainting=needs_repainting,
        )

    async def add_sticker_to_set(
        self,
        *,
        user_id: int,
        name: str,
        sticker: InputSticker,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#addstickertoset"""
        return await self.call_api(
            "addStickerToSet", user_id=user_id, name=name, sticker=sticker
        )

    async def set_sticker_position_in_set(
        self,
        *,
        sticker: str,
        position: int,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setstickerpositioninset"""
        return await self.call_api(
            "setStickerPositionInSet", sticker=sticker, position=position
        )

    async def delete_sticker_from_set(
        self,
        *,
        sticker: str,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deletestickerfromset"""
        return await self.call_api("deleteStickerFromSet", sticker=sticker)

    async def replace_sticker_in_set(
        self,
        *,
        user_id: int,
        name: str,
        old_sticker: str,
        sticker: InputSticker,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#replacestickerinset"""
        return await self.call_api(
            "replaceStickerInSet",
            user_id=user_id,
            name=name,
            old_sticker=old_sticker,
            sticker=sticker,
        )

    async def set_sticker_emoji_list(
        self,
        *,
        sticker: str,
        emoji_list: list[str],
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setstickeremojilist"""
        return await self.call_api(
            "setStickerEmojiList", sticker=sticker, emoji_list=emoji_list
        )

    async def set_sticker_keywords(
        self,
        *,
        sticker: str,
        keywords: list[str] | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setstickerkeywords"""
        return await self.call_api(
            "setStickerKeywords", sticker=sticker, keywords=keywords
        )

    async def set_sticker_mask_position(
        self,
        *,
        sticker: str,
        mask_position: MaskPosition | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setstickermaskposition"""
        return await self.call_api(
            "setStickerMaskPosition", sticker=sticker, mask_position=mask_position
        )

    async def set_sticker_set_title(
        self,
        *,
        name: str,
        title: str,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setstickersettitle"""
        return await self.call_api("setStickerSetTitle", name=name, title=title)

    async def set_sticker_set_thumbnail(
        self,
        *,
        name: str,
        user_id: int,
        thumbnail: InputFile | str | None = None,
        format: Literal["static", "animated", "video"],
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setstickersetthumbnail"""
        return await self.call_api(
            "setStickerSetThumbnail",
            name=name,
            user_id=user_id,
            thumbnail=thumbnail,
            format=format,
        )

    async def set_custom_emoji_sticker_set_thumbnail(
        self,
        *,
        name: str,
        custom_emoji_id: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setcustomemojistickersetthumbnail"""
        return await self.call_api(
            "setCustomEmojiStickerSetThumbnail",
            name=name,
            custom_emoji_id=custom_emoji_id,
        )

    async def delete_sticker_set(
        self,
        *,
        name: str,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deletestickerset"""
        return await self.call_api("deleteStickerSet", name=name)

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
        return await self.call_api(
            "sendRichMessage",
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
        )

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
        return await self.call_api(
            "sendRichMessageDraft",
            chat_id=chat_id,
            message_thread_id=message_thread_id,
            draft_id=draft_id,
            rich_message=rich_message,
            can_stop=can_stop,
            keep_on_stop=keep_on_stop,
        )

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
        return await self.call_api(
            "answerInlineQuery",
            inline_query_id=inline_query_id,
            results=results,
            cache_time=cache_time,
            is_personal=is_personal,
            next_offset=next_offset,
            button=button,
        )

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
        return await self.call_api(
            "sendInvoice",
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
        )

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
        return await self.call_api(
            "createInvoiceLink",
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
        )

    async def answer_shipping_query(
        self,
        *,
        shipping_query_id: str,
        ok: bool,
        shipping_options: list[ShippingOption] | None = None,
        error_message: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#answershippingquery"""
        return await self.call_api(
            "answerShippingQuery",
            shipping_query_id=shipping_query_id,
            ok=ok,
            shipping_options=shipping_options,
            error_message=error_message,
        )

    async def answer_pre_checkout_query(
        self,
        *,
        pre_checkout_query_id: str,
        ok: bool,
        error_message: str | None = None,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#answerprecheckoutquery"""
        return await self.call_api(
            "answerPreCheckoutQuery",
            pre_checkout_query_id=pre_checkout_query_id,
            ok=ok,
            error_message=error_message,
        )

    async def get_my_star_balance(self) -> StarAmount:
        """https://core.telegram.org/bots/api#getmystarbalance"""
        return await self.call_api("getMyStarBalance")

    async def get_star_transactions(
        self,
        *,
        offset: int | None = None,
        limit: int | None = None,
    ) -> StarTransactions:
        """https://core.telegram.org/bots/api#getstartransactions"""
        return await self.call_api("getStarTransactions", offset=offset, limit=limit)

    async def refund_star_payment(
        self,
        *,
        user_id: int,
        telegram_payment_charge_id: str,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#refundstarpayment"""
        return await self.call_api(
            "refundStarPayment",
            user_id=user_id,
            telegram_payment_charge_id=telegram_payment_charge_id,
        )

    async def edit_user_star_subscription(
        self,
        *,
        user_id: int,
        telegram_payment_charge_id: str,
        is_canceled: bool,
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#edituserstarsubscription"""
        return await self.call_api(
            "editUserStarSubscription",
            user_id=user_id,
            telegram_payment_charge_id=telegram_payment_charge_id,
            is_canceled=is_canceled,
        )

    async def set_passport_data_errors(
        self,
        *,
        user_id: int,
        errors: list[PassportElementError],
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setpassportdataerrors"""
        return await self.call_api(
            "setPassportDataErrors", user_id=user_id, errors=errors
        )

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
        return await self.call_api(
            "sendGame",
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
        )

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
        return await self.call_api(
            "setGameScore",
            user_id=user_id,
            score=score,
            force=force,
            disable_edit_message=disable_edit_message,
            chat_id=chat_id,
            message_id=message_id,
            inline_message_id=inline_message_id,
        )

    async def get_game_high_scores(
        self,
        *,
        user_id: int,
        chat_id: int | None = None,
        message_id: int | None = None,
        inline_message_id: str | None = None,
    ) -> list[GameHighScore]:
        """https://core.telegram.org/bots/api#getgamehighscores"""
        return await self.call_api(
            "getGameHighScores",
            user_id=user_id,
            chat_id=chat_id,
            message_id=message_id,
            inline_message_id=inline_message_id,
        )
