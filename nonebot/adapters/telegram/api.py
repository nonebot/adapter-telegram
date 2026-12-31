# Telegram Bot API 10.5，由 scripts/generate.py 生成。
from typing import Unpack, Literal
from functools import cache

from pydantic import TypeAdapter

from nonebot.adapters import Bot as BaseBot

from . import params
from .model import (
    File,
    Poll,
    Gifts,
    Story,
    Update,
    BotName,
    Message,
    Sticker,
    MessageId,
    BotCommand,
    ChatMember,
    ForumTopic,
    MenuButton,
    OwnedGifts,
    StarAmount,
    StickerSet,
    UniqueGift,
    BotFullInfo,
    WebhookInfo,
    ChatFullInfo,
    GameHighScore,
    BotDescription,
    ChatInviteLink,
    UserChatBoosts,
    SentGuestMessage,
    StarTransactions,
    BotAccessSettings,
    SentWebAppMessage,
    UserProfileAudios,
    UserProfilePhotos,
    BusinessConnection,
    BotShortDescription,
    PreparedInlineMessage,
    PreparedKeyboardButton,
    ChatAdministratorRights,
    ChatShareThemeBackdrops,
)

_type_adapter = cache(TypeAdapter)


class API(BaseBot):
    async def get_updates(
        self, **kwargs: Unpack[params.GetUpdatesParams]
    ) -> list[Update]:
        """https://core.telegram.org/bots/api#getupdates"""
        response = await self.call_api(
            "getUpdates", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(list[Update]).validate_python(response)

    async def set_webhook(
        self, **kwargs: Unpack[params.SetWebhookParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setwebhook"""
        response = await self.call_api(
            "setWebhook", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def delete_webhook(
        self, **kwargs: Unpack[params.DeleteWebhookParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deletewebhook"""
        response = await self.call_api(
            "deleteWebhook", **{k: v for k, v in kwargs.items() if v is not None}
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

    async def send_message(self, **kwargs: Unpack[params.SendMessageParams]) -> Message:
        """https://core.telegram.org/bots/api#sendmessage"""
        response = await self.call_api(
            "sendMessage", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return Message.model_validate(response)

    async def forward_message(
        self, **kwargs: Unpack[params.ForwardMessageParams]
    ) -> Message:
        """https://core.telegram.org/bots/api#forwardmessage"""
        response = await self.call_api(
            "forwardMessage", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return Message.model_validate(response)

    async def forward_messages(
        self, **kwargs: Unpack[params.ForwardMessagesParams]
    ) -> list[MessageId]:
        """https://core.telegram.org/bots/api#forwardmessages"""
        response = await self.call_api(
            "forwardMessages", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(list[MessageId]).validate_python(response)

    async def copy_message(
        self, **kwargs: Unpack[params.CopyMessageParams]
    ) -> MessageId:
        """https://core.telegram.org/bots/api#copymessage"""
        response = await self.call_api(
            "copyMessage", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return MessageId.model_validate(response)

    async def copy_messages(
        self, **kwargs: Unpack[params.CopyMessagesParams]
    ) -> list[MessageId]:
        """https://core.telegram.org/bots/api#copymessages"""
        response = await self.call_api(
            "copyMessages", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(list[MessageId]).validate_python(response)

    async def send_photo(self, **kwargs: Unpack[params.SendPhotoParams]) -> Message:
        """https://core.telegram.org/bots/api#sendphoto"""
        response = await self.call_api(
            "sendPhoto", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return Message.model_validate(response)

    async def send_live_photo(
        self, **kwargs: Unpack[params.SendLivePhotoParams]
    ) -> Message:
        """https://core.telegram.org/bots/api#sendlivephoto"""
        response = await self.call_api(
            "sendLivePhoto", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return Message.model_validate(response)

    async def send_audio(self, **kwargs: Unpack[params.SendAudioParams]) -> Message:
        """https://core.telegram.org/bots/api#sendaudio"""
        response = await self.call_api(
            "sendAudio", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return Message.model_validate(response)

    async def send_document(
        self, **kwargs: Unpack[params.SendDocumentParams]
    ) -> Message:
        """https://core.telegram.org/bots/api#senddocument"""
        response = await self.call_api(
            "sendDocument", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return Message.model_validate(response)

    async def send_video(self, **kwargs: Unpack[params.SendVideoParams]) -> Message:
        """https://core.telegram.org/bots/api#sendvideo"""
        response = await self.call_api(
            "sendVideo", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return Message.model_validate(response)

    async def send_animation(
        self, **kwargs: Unpack[params.SendAnimationParams]
    ) -> Message:
        """https://core.telegram.org/bots/api#sendanimation"""
        response = await self.call_api(
            "sendAnimation", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return Message.model_validate(response)

    async def send_voice(self, **kwargs: Unpack[params.SendVoiceParams]) -> Message:
        """https://core.telegram.org/bots/api#sendvoice"""
        response = await self.call_api(
            "sendVoice", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return Message.model_validate(response)

    async def send_video_note(
        self, **kwargs: Unpack[params.SendVideoNoteParams]
    ) -> Message:
        """https://core.telegram.org/bots/api#sendvideonote"""
        response = await self.call_api(
            "sendVideoNote", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return Message.model_validate(response)

    async def send_widget(self, **kwargs: Unpack[params.SendWidgetParams]) -> Message:
        """https://core.telegram.org/bots/api#sendwidget"""
        response = await self.call_api(
            "sendWidget", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return Message.model_validate(response)

    async def send_shared_widget(
        self, **kwargs: Unpack[params.SendSharedWidgetParams]
    ) -> Message:
        """https://core.telegram.org/bots/api#sendsharedwidget"""
        response = await self.call_api(
            "sendSharedWidget", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return Message.model_validate(response)

    async def send_paid_media(
        self, **kwargs: Unpack[params.SendPaidMediaParams]
    ) -> Message:
        """https://core.telegram.org/bots/api#sendpaidmedia"""
        response = await self.call_api(
            "sendPaidMedia", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return Message.model_validate(response)

    async def send_media_group(
        self, **kwargs: Unpack[params.SendMediaGroupParams]
    ) -> list[Message]:
        """https://core.telegram.org/bots/api#sendmediagroup"""
        response = await self.call_api(
            "sendMediaGroup", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(list[Message]).validate_python(response)

    async def send_location(
        self, **kwargs: Unpack[params.SendLocationParams]
    ) -> Message:
        """https://core.telegram.org/bots/api#sendlocation"""
        response = await self.call_api(
            "sendLocation", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return Message.model_validate(response)

    async def send_venue(self, **kwargs: Unpack[params.SendVenueParams]) -> Message:
        """https://core.telegram.org/bots/api#sendvenue"""
        response = await self.call_api(
            "sendVenue", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return Message.model_validate(response)

    async def send_contact(self, **kwargs: Unpack[params.SendContactParams]) -> Message:
        """https://core.telegram.org/bots/api#sendcontact"""
        response = await self.call_api(
            "sendContact", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return Message.model_validate(response)

    async def send_poll(self, **kwargs: Unpack[params.SendPollParams]) -> Message:
        """https://core.telegram.org/bots/api#sendpoll"""
        response = await self.call_api(
            "sendPoll", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return Message.model_validate(response)

    async def send_checklist(
        self, **kwargs: Unpack[params.SendChecklistParams]
    ) -> Message:
        """https://core.telegram.org/bots/api#sendchecklist"""
        response = await self.call_api(
            "sendChecklist", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return Message.model_validate(response)

    async def send_dice(self, **kwargs: Unpack[params.SendDiceParams]) -> Message:
        """https://core.telegram.org/bots/api#senddice"""
        response = await self.call_api(
            "sendDice", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return Message.model_validate(response)

    async def send_message_draft(
        self, **kwargs: Unpack[params.SendMessageDraftParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#sendmessagedraft"""
        response = await self.call_api(
            "sendMessageDraft", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def send_chat_action(
        self, **kwargs: Unpack[params.SendChatActionParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#sendchataction"""
        response = await self.call_api(
            "sendChatAction", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_message_reaction(
        self, **kwargs: Unpack[params.SetMessageReactionParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setmessagereaction"""
        response = await self.call_api(
            "setMessageReaction", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def get_user_profile_photos(
        self, **kwargs: Unpack[params.GetUserProfilePhotosParams]
    ) -> UserProfilePhotos:
        """https://core.telegram.org/bots/api#getuserprofilephotos"""
        response = await self.call_api(
            "getUserProfilePhotos", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return UserProfilePhotos.model_validate(response)

    async def get_user_profile_audios(
        self, **kwargs: Unpack[params.GetUserProfileAudiosParams]
    ) -> UserProfileAudios:
        """https://core.telegram.org/bots/api#getuserprofileaudios"""
        response = await self.call_api(
            "getUserProfileAudios", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return UserProfileAudios.model_validate(response)

    async def set_user_emoji_status(
        self, **kwargs: Unpack[params.SetUserEmojiStatusParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setuseremojistatus"""
        response = await self.call_api(
            "setUserEmojiStatus", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def get_file(self, **kwargs: Unpack[params.GetFileParams]) -> File:
        """https://core.telegram.org/bots/api#getfile"""
        response = await self.call_api("getFile", **kwargs)
        return File.model_validate(response)

    async def ban_chat_member(
        self, **kwargs: Unpack[params.BanChatMemberParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#banchatmember"""
        response = await self.call_api(
            "banChatMember", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def unban_chat_member(
        self, **kwargs: Unpack[params.UnbanChatMemberParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#unbanchatmember"""
        response = await self.call_api(
            "unbanChatMember", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def restrict_chat_member(
        self, **kwargs: Unpack[params.RestrictChatMemberParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#restrictchatmember"""
        response = await self.call_api(
            "restrictChatMember", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def promote_chat_member(
        self, **kwargs: Unpack[params.PromoteChatMemberParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#promotechatmember"""
        response = await self.call_api(
            "promoteChatMember", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_chat_administrator_custom_title(
        self, **kwargs: Unpack[params.SetChatAdministratorCustomTitleParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setchatadministratorcustomtitle"""
        response = await self.call_api("setChatAdministratorCustomTitle", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_chat_member_tag(
        self, **kwargs: Unpack[params.SetChatMemberTagParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setchatmembertag"""
        response = await self.call_api(
            "setChatMemberTag", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def ban_chat_sender_chat(
        self, **kwargs: Unpack[params.BanChatSenderChatParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#banchatsenderchat"""
        response = await self.call_api("banChatSenderChat", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def unban_chat_sender_chat(
        self, **kwargs: Unpack[params.UnbanChatSenderChatParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#unbanchatsenderchat"""
        response = await self.call_api("unbanChatSenderChat", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_chat_permissions(
        self, **kwargs: Unpack[params.SetChatPermissionsParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setchatpermissions"""
        response = await self.call_api(
            "setChatPermissions", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def export_chat_invite_link(
        self, **kwargs: Unpack[params.ExportChatInviteLinkParams]
    ) -> str:
        """https://core.telegram.org/bots/api#exportchatinvitelink"""
        response = await self.call_api("exportChatInviteLink", **kwargs)
        return _type_adapter(str).validate_python(response)

    async def create_chat_invite_link(
        self, **kwargs: Unpack[params.CreateChatInviteLinkParams]
    ) -> ChatInviteLink:
        """https://core.telegram.org/bots/api#createchatinvitelink"""
        response = await self.call_api(
            "createChatInviteLink", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return ChatInviteLink.model_validate(response)

    async def edit_chat_invite_link(
        self, **kwargs: Unpack[params.EditChatInviteLinkParams]
    ) -> ChatInviteLink:
        """https://core.telegram.org/bots/api#editchatinvitelink"""
        response = await self.call_api(
            "editChatInviteLink", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return ChatInviteLink.model_validate(response)

    async def create_chat_subscription_invite_link(
        self, **kwargs: Unpack[params.CreateChatSubscriptionInviteLinkParams]
    ) -> ChatInviteLink:
        """https://core.telegram.org/bots/api#createchatsubscriptioninvitelink"""
        response = await self.call_api(
            "createChatSubscriptionInviteLink",
            **{k: v for k, v in kwargs.items() if v is not None},
        )
        return ChatInviteLink.model_validate(response)

    async def edit_chat_subscription_invite_link(
        self, **kwargs: Unpack[params.EditChatSubscriptionInviteLinkParams]
    ) -> ChatInviteLink:
        """https://core.telegram.org/bots/api#editchatsubscriptioninvitelink"""
        response = await self.call_api(
            "editChatSubscriptionInviteLink",
            **{k: v for k, v in kwargs.items() if v is not None},
        )
        return ChatInviteLink.model_validate(response)

    async def revoke_chat_invite_link(
        self, **kwargs: Unpack[params.RevokeChatInviteLinkParams]
    ) -> ChatInviteLink:
        """https://core.telegram.org/bots/api#revokechatinvitelink"""
        response = await self.call_api("revokeChatInviteLink", **kwargs)
        return ChatInviteLink.model_validate(response)

    async def approve_chat_join_request(
        self, **kwargs: Unpack[params.ApproveChatJoinRequestParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#approvechatjoinrequest"""
        response = await self.call_api("approveChatJoinRequest", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def decline_chat_join_request(
        self, **kwargs: Unpack[params.DeclineChatJoinRequestParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#declinechatjoinrequest"""
        response = await self.call_api("declineChatJoinRequest", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def answer_chat_join_request_query(
        self, **kwargs: Unpack[params.AnswerChatJoinRequestQueryParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#answerchatjoinrequestquery"""
        response = await self.call_api("answerChatJoinRequestQuery", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def send_chat_join_request_web_app(
        self, **kwargs: Unpack[params.SendChatJoinRequestWebAppParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#sendchatjoinrequestwebapp"""
        response = await self.call_api("sendChatJoinRequestWebApp", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_chat_photo(
        self, **kwargs: Unpack[params.SetChatPhotoParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setchatphoto"""
        response = await self.call_api("setChatPhoto", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def delete_chat_photo(
        self, **kwargs: Unpack[params.DeleteChatPhotoParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deletechatphoto"""
        response = await self.call_api("deleteChatPhoto", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_chat_title(
        self, **kwargs: Unpack[params.SetChatTitleParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setchattitle"""
        response = await self.call_api("setChatTitle", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_chat_description(
        self, **kwargs: Unpack[params.SetChatDescriptionParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setchatdescription"""
        response = await self.call_api(
            "setChatDescription", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def pin_chat_message(
        self, **kwargs: Unpack[params.PinChatMessageParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#pinchatmessage"""
        response = await self.call_api(
            "pinChatMessage", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def unpin_chat_message(
        self, **kwargs: Unpack[params.UnpinChatMessageParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#unpinchatmessage"""
        response = await self.call_api(
            "unpinChatMessage", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def unpin_all_chat_messages(
        self, **kwargs: Unpack[params.UnpinAllChatMessagesParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#unpinallchatmessages"""
        response = await self.call_api("unpinAllChatMessages", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def leave_chat(
        self, **kwargs: Unpack[params.LeaveChatParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#leavechat"""
        response = await self.call_api("leaveChat", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def get_chat(self, **kwargs: Unpack[params.GetChatParams]) -> ChatFullInfo:
        """https://core.telegram.org/bots/api#getchat"""
        response = await self.call_api("getChat", **kwargs)
        return ChatFullInfo.model_validate(response)

    async def get_chat_administrators(
        self, **kwargs: Unpack[params.GetChatAdministratorsParams]
    ) -> list[ChatMember]:
        """https://core.telegram.org/bots/api#getchatadministrators"""
        response = await self.call_api(
            "getChatAdministrators",
            **{k: v for k, v in kwargs.items() if v is not None},
        )
        return _type_adapter(list[ChatMember]).validate_python(response)

    async def get_chat_member_count(
        self, **kwargs: Unpack[params.GetChatMemberCountParams]
    ) -> int:
        """https://core.telegram.org/bots/api#getchatmembercount"""
        response = await self.call_api("getChatMemberCount", **kwargs)
        return _type_adapter(int).validate_python(response)

    async def get_chat_member(
        self, **kwargs: Unpack[params.GetChatMemberParams]
    ) -> ChatMember:
        """https://core.telegram.org/bots/api#getchatmember"""
        response = await self.call_api("getChatMember", **kwargs)
        return _type_adapter(ChatMember).validate_python(response)

    async def get_chat_share_theme_backdrops(self) -> ChatShareThemeBackdrops:
        """https://core.telegram.org/bots/api#getchatsharethemebackdrops"""
        response = await self.call_api("getChatShareThemeBackdrops")
        return ChatShareThemeBackdrops.model_validate(response)

    async def get_user_personal_chat_messages(
        self, **kwargs: Unpack[params.GetUserPersonalChatMessagesParams]
    ) -> list[Message]:
        """https://core.telegram.org/bots/api#getuserpersonalchatmessages"""
        response = await self.call_api("getUserPersonalChatMessages", **kwargs)
        return _type_adapter(list[Message]).validate_python(response)

    async def set_chat_sticker_set(
        self, **kwargs: Unpack[params.SetChatStickerSetParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setchatstickerset"""
        response = await self.call_api("setChatStickerSet", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def delete_chat_sticker_set(
        self, **kwargs: Unpack[params.DeleteChatStickerSetParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deletechatstickerset"""
        response = await self.call_api("deleteChatStickerSet", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def get_forum_topic_icon_stickers(self) -> list[Sticker]:
        """https://core.telegram.org/bots/api#getforumtopiciconstickers"""
        response = await self.call_api("getForumTopicIconStickers")
        return _type_adapter(list[Sticker]).validate_python(response)

    async def create_forum_topic(
        self, **kwargs: Unpack[params.CreateForumTopicParams]
    ) -> ForumTopic:
        """https://core.telegram.org/bots/api#createforumtopic"""
        response = await self.call_api(
            "createForumTopic", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return ForumTopic.model_validate(response)

    async def edit_forum_topic(
        self, **kwargs: Unpack[params.EditForumTopicParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#editforumtopic"""
        response = await self.call_api(
            "editForumTopic", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def close_forum_topic(
        self, **kwargs: Unpack[params.CloseForumTopicParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#closeforumtopic"""
        response = await self.call_api("closeForumTopic", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def reopen_forum_topic(
        self, **kwargs: Unpack[params.ReopenForumTopicParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#reopenforumtopic"""
        response = await self.call_api("reopenForumTopic", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def delete_forum_topic(
        self, **kwargs: Unpack[params.DeleteForumTopicParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deleteforumtopic"""
        response = await self.call_api("deleteForumTopic", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def unpin_all_forum_topic_messages(
        self, **kwargs: Unpack[params.UnpinAllForumTopicMessagesParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#unpinallforumtopicmessages"""
        response = await self.call_api("unpinAllForumTopicMessages", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def edit_general_forum_topic(
        self, **kwargs: Unpack[params.EditGeneralForumTopicParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#editgeneralforumtopic"""
        response = await self.call_api("editGeneralForumTopic", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def close_general_forum_topic(
        self, **kwargs: Unpack[params.CloseGeneralForumTopicParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#closegeneralforumtopic"""
        response = await self.call_api("closeGeneralForumTopic", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def reopen_general_forum_topic(
        self, **kwargs: Unpack[params.ReopenGeneralForumTopicParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#reopengeneralforumtopic"""
        response = await self.call_api("reopenGeneralForumTopic", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def hide_general_forum_topic(
        self, **kwargs: Unpack[params.HideGeneralForumTopicParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#hidegeneralforumtopic"""
        response = await self.call_api("hideGeneralForumTopic", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def unhide_general_forum_topic(
        self, **kwargs: Unpack[params.UnhideGeneralForumTopicParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#unhidegeneralforumtopic"""
        response = await self.call_api("unhideGeneralForumTopic", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def unpin_all_general_forum_topic_messages(
        self, **kwargs: Unpack[params.UnpinAllGeneralForumTopicMessagesParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#unpinallgeneralforumtopicmessages"""
        response = await self.call_api("unpinAllGeneralForumTopicMessages", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def answer_callback_query(
        self, **kwargs: Unpack[params.AnswerCallbackQueryParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#answercallbackquery"""
        response = await self.call_api(
            "answerCallbackQuery", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def answer_widget_query(
        self, **kwargs: Unpack[params.AnswerWidgetQueryParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#answerwidgetquery"""
        response = await self.call_api(
            "answerWidgetQuery", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def answer_guest_query(
        self, **kwargs: Unpack[params.AnswerGuestQueryParams]
    ) -> SentGuestMessage:
        """https://core.telegram.org/bots/api#answerguestquery"""
        response = await self.call_api("answerGuestQuery", **kwargs)
        return SentGuestMessage.model_validate(response)

    async def get_user_chat_boosts(
        self, **kwargs: Unpack[params.GetUserChatBoostsParams]
    ) -> UserChatBoosts:
        """https://core.telegram.org/bots/api#getuserchatboosts"""
        response = await self.call_api("getUserChatBoosts", **kwargs)
        return UserChatBoosts.model_validate(response)

    async def get_business_connection(
        self, **kwargs: Unpack[params.GetBusinessConnectionParams]
    ) -> BusinessConnection:
        """https://core.telegram.org/bots/api#getbusinessconnection"""
        response = await self.call_api("getBusinessConnection", **kwargs)
        return BusinessConnection.model_validate(response)

    async def get_managed_bot_token(
        self, **kwargs: Unpack[params.GetManagedBotTokenParams]
    ) -> str:
        """https://core.telegram.org/bots/api#getmanagedbottoken"""
        response = await self.call_api("getManagedBotToken", **kwargs)
        return _type_adapter(str).validate_python(response)

    async def replace_managed_bot_token(
        self, **kwargs: Unpack[params.ReplaceManagedBotTokenParams]
    ) -> str:
        """https://core.telegram.org/bots/api#replacemanagedbottoken"""
        response = await self.call_api("replaceManagedBotToken", **kwargs)
        return _type_adapter(str).validate_python(response)

    async def get_managed_bot_access_settings(
        self, **kwargs: Unpack[params.GetManagedBotAccessSettingsParams]
    ) -> BotAccessSettings:
        """https://core.telegram.org/bots/api#getmanagedbotaccesssettings"""
        response = await self.call_api("getManagedBotAccessSettings", **kwargs)
        return BotAccessSettings.model_validate(response)

    async def set_managed_bot_access_settings(
        self, **kwargs: Unpack[params.SetManagedBotAccessSettingsParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setmanagedbotaccesssettings"""
        response = await self.call_api(
            "setManagedBotAccessSettings",
            **{k: v for k, v in kwargs.items() if v is not None},
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_my_settings(
        self, **kwargs: Unpack[params.SetMySettingsParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setmysettings"""
        response = await self.call_api(
            "setMySettings", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_my_commands(
        self, **kwargs: Unpack[params.SetMyCommandsParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setmycommands"""
        response = await self.call_api(
            "setMyCommands", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def delete_my_commands(
        self, **kwargs: Unpack[params.DeleteMyCommandsParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deletemycommands"""
        response = await self.call_api(
            "deleteMyCommands", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def get_my_commands(
        self, **kwargs: Unpack[params.GetMyCommandsParams]
    ) -> list[BotCommand]:
        """https://core.telegram.org/bots/api#getmycommands"""
        response = await self.call_api(
            "getMyCommands", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(list[BotCommand]).validate_python(response)

    async def set_my_name(
        self, **kwargs: Unpack[params.SetMyNameParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setmyname"""
        response = await self.call_api(
            "setMyName", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def get_my_name(self, **kwargs: Unpack[params.GetMyNameParams]) -> BotName:
        """https://core.telegram.org/bots/api#getmyname"""
        response = await self.call_api(
            "getMyName", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return BotName.model_validate(response)

    async def set_my_description(
        self, **kwargs: Unpack[params.SetMyDescriptionParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setmydescription"""
        response = await self.call_api(
            "setMyDescription", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def get_my_description(
        self, **kwargs: Unpack[params.GetMyDescriptionParams]
    ) -> BotDescription:
        """https://core.telegram.org/bots/api#getmydescription"""
        response = await self.call_api(
            "getMyDescription", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return BotDescription.model_validate(response)

    async def set_my_short_description(
        self, **kwargs: Unpack[params.SetMyShortDescriptionParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setmyshortdescription"""
        response = await self.call_api(
            "setMyShortDescription",
            **{k: v for k, v in kwargs.items() if v is not None},
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def get_my_short_description(
        self, **kwargs: Unpack[params.GetMyShortDescriptionParams]
    ) -> BotShortDescription:
        """https://core.telegram.org/bots/api#getmyshortdescription"""
        response = await self.call_api(
            "getMyShortDescription",
            **{k: v for k, v in kwargs.items() if v is not None},
        )
        return BotShortDescription.model_validate(response)

    async def set_my_profile_photo(
        self, **kwargs: Unpack[params.SetMyProfilePhotoParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setmyprofilephoto"""
        response = await self.call_api("setMyProfilePhoto", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def remove_my_profile_photo(self) -> Literal[True]:
        """https://core.telegram.org/bots/api#removemyprofilephoto"""
        response = await self.call_api("removeMyProfilePhoto")
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_chat_menu_button(
        self, **kwargs: Unpack[params.SetChatMenuButtonParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setchatmenubutton"""
        response = await self.call_api(
            "setChatMenuButton", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def get_chat_menu_button(
        self, **kwargs: Unpack[params.GetChatMenuButtonParams]
    ) -> MenuButton:
        """https://core.telegram.org/bots/api#getchatmenubutton"""
        response = await self.call_api(
            "getChatMenuButton", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(MenuButton).validate_python(response)

    async def set_my_default_administrator_rights(
        self, **kwargs: Unpack[params.SetMyDefaultAdministratorRightsParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setmydefaultadministratorrights"""
        response = await self.call_api(
            "setMyDefaultAdministratorRights",
            **{k: v for k, v in kwargs.items() if v is not None},
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def get_my_default_administrator_rights(
        self, **kwargs: Unpack[params.GetMyDefaultAdministratorRightsParams]
    ) -> ChatAdministratorRights:
        """https://core.telegram.org/bots/api#getmydefaultadministratorrights"""
        response = await self.call_api(
            "getMyDefaultAdministratorRights",
            **{k: v for k, v in kwargs.items() if v is not None},
        )
        return ChatAdministratorRights.model_validate(response)

    async def get_available_gifts(self) -> Gifts:
        """https://core.telegram.org/bots/api#getavailablegifts"""
        response = await self.call_api("getAvailableGifts")
        return Gifts.model_validate(response)

    async def send_gift(self, **kwargs: Unpack[params.SendGiftParams]) -> Literal[True]:
        """https://core.telegram.org/bots/api#sendgift"""
        response = await self.call_api(
            "sendGift", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def gift_premium_subscription(
        self, **kwargs: Unpack[params.GiftPremiumSubscriptionParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#giftpremiumsubscription"""
        response = await self.call_api(
            "giftPremiumSubscription",
            **{k: v for k, v in kwargs.items() if v is not None},
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def verify_user(
        self, **kwargs: Unpack[params.VerifyUserParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#verifyuser"""
        response = await self.call_api(
            "verifyUser", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def verify_chat(
        self, **kwargs: Unpack[params.VerifyChatParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#verifychat"""
        response = await self.call_api(
            "verifyChat", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def remove_user_verification(
        self, **kwargs: Unpack[params.RemoveUserVerificationParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#removeuserverification"""
        response = await self.call_api("removeUserVerification", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def remove_chat_verification(
        self, **kwargs: Unpack[params.RemoveChatVerificationParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#removechatverification"""
        response = await self.call_api("removeChatVerification", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def read_business_message(
        self, **kwargs: Unpack[params.ReadBusinessMessageParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#readbusinessmessage"""
        response = await self.call_api("readBusinessMessage", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def delete_business_messages(
        self, **kwargs: Unpack[params.DeleteBusinessMessagesParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deletebusinessmessages"""
        response = await self.call_api("deleteBusinessMessages", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_business_account_name(
        self, **kwargs: Unpack[params.SetBusinessAccountNameParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setbusinessaccountname"""
        response = await self.call_api(
            "setBusinessAccountName",
            **{k: v for k, v in kwargs.items() if v is not None},
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_business_account_username(
        self, **kwargs: Unpack[params.SetBusinessAccountUsernameParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setbusinessaccountusername"""
        response = await self.call_api(
            "setBusinessAccountUsername",
            **{k: v for k, v in kwargs.items() if v is not None},
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_business_account_bio(
        self, **kwargs: Unpack[params.SetBusinessAccountBioParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setbusinessaccountbio"""
        response = await self.call_api(
            "setBusinessAccountBio",
            **{k: v for k, v in kwargs.items() if v is not None},
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_business_account_profile_photo(
        self, **kwargs: Unpack[params.SetBusinessAccountProfilePhotoParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setbusinessaccountprofilephoto"""
        response = await self.call_api(
            "setBusinessAccountProfilePhoto",
            **{k: v for k, v in kwargs.items() if v is not None},
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def remove_business_account_profile_photo(
        self, **kwargs: Unpack[params.RemoveBusinessAccountProfilePhotoParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#removebusinessaccountprofilephoto"""
        response = await self.call_api(
            "removeBusinessAccountProfilePhoto",
            **{k: v for k, v in kwargs.items() if v is not None},
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_business_account_gift_settings(
        self, **kwargs: Unpack[params.SetBusinessAccountGiftSettingsParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setbusinessaccountgiftsettings"""
        response = await self.call_api("setBusinessAccountGiftSettings", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def get_business_account_star_balance(
        self, **kwargs: Unpack[params.GetBusinessAccountStarBalanceParams]
    ) -> StarAmount:
        """https://core.telegram.org/bots/api#getbusinessaccountstarbalance"""
        response = await self.call_api("getBusinessAccountStarBalance", **kwargs)
        return StarAmount.model_validate(response)

    async def transfer_business_account_stars(
        self, **kwargs: Unpack[params.TransferBusinessAccountStarsParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#transferbusinessaccountstars"""
        response = await self.call_api("transferBusinessAccountStars", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def get_business_account_gifts(
        self, **kwargs: Unpack[params.GetBusinessAccountGiftsParams]
    ) -> OwnedGifts:
        """https://core.telegram.org/bots/api#getbusinessaccountgifts"""
        response = await self.call_api(
            "getBusinessAccountGifts",
            **{k: v for k, v in kwargs.items() if v is not None},
        )
        return OwnedGifts.model_validate(response)

    async def get_user_gifts(
        self, **kwargs: Unpack[params.GetUserGiftsParams]
    ) -> OwnedGifts:
        """https://core.telegram.org/bots/api#getusergifts"""
        response = await self.call_api(
            "getUserGifts", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return OwnedGifts.model_validate(response)

    async def get_chat_gifts(
        self, **kwargs: Unpack[params.GetChatGiftsParams]
    ) -> OwnedGifts:
        """https://core.telegram.org/bots/api#getchatgifts"""
        response = await self.call_api(
            "getChatGifts", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return OwnedGifts.model_validate(response)

    async def get_unique_gift(
        self, **kwargs: Unpack[params.GetUniqueGiftParams]
    ) -> UniqueGift:
        """https://core.telegram.org/bots/api#getuniquegift"""
        response = await self.call_api("getUniqueGift", **kwargs)
        return UniqueGift.model_validate(response)

    async def convert_gift_to_stars(
        self, **kwargs: Unpack[params.ConvertGiftToStarsParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#convertgifttostars"""
        response = await self.call_api("convertGiftToStars", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def upgrade_gift(
        self, **kwargs: Unpack[params.UpgradeGiftParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#upgradegift"""
        response = await self.call_api(
            "upgradeGift", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def transfer_gift(
        self, **kwargs: Unpack[params.TransferGiftParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#transfergift"""
        response = await self.call_api(
            "transferGift", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def delete_business_account_gift(
        self, **kwargs: Unpack[params.DeleteBusinessAccountGiftParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deletebusinessaccountgift"""
        response = await self.call_api("deleteBusinessAccountGift", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def post_story(self, **kwargs: Unpack[params.PostStoryParams]) -> Story:
        """https://core.telegram.org/bots/api#poststory"""
        response = await self.call_api(
            "postStory", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return Story.model_validate(response)

    async def repost_story(self, **kwargs: Unpack[params.RepostStoryParams]) -> Story:
        """https://core.telegram.org/bots/api#repoststory"""
        response = await self.call_api(
            "repostStory", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return Story.model_validate(response)

    async def edit_story(self, **kwargs: Unpack[params.EditStoryParams]) -> Story:
        """https://core.telegram.org/bots/api#editstory"""
        response = await self.call_api(
            "editStory", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return Story.model_validate(response)

    async def delete_story(
        self, **kwargs: Unpack[params.DeleteStoryParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deletestory"""
        response = await self.call_api("deleteStory", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def answer_web_app_query(
        self, **kwargs: Unpack[params.AnswerWebAppQueryParams]
    ) -> SentWebAppMessage:
        """https://core.telegram.org/bots/api#answerwebappquery"""
        response = await self.call_api("answerWebAppQuery", **kwargs)
        return SentWebAppMessage.model_validate(response)

    async def save_prepared_inline_message(
        self, **kwargs: Unpack[params.SavePreparedInlineMessageParams]
    ) -> PreparedInlineMessage:
        """https://core.telegram.org/bots/api#savepreparedinlinemessage"""
        response = await self.call_api(
            "savePreparedInlineMessage",
            **{k: v for k, v in kwargs.items() if v is not None},
        )
        return PreparedInlineMessage.model_validate(response)

    async def save_prepared_keyboard_button(
        self, **kwargs: Unpack[params.SavePreparedKeyboardButtonParams]
    ) -> PreparedKeyboardButton:
        """https://core.telegram.org/bots/api#savepreparedkeyboardbutton"""
        response = await self.call_api("savePreparedKeyboardButton", **kwargs)
        return PreparedKeyboardButton.model_validate(response)

    async def edit_message_text(
        self, **kwargs: Unpack[params.EditMessageTextParams]
    ) -> Message | Literal[True]:
        """https://core.telegram.org/bots/api#editmessagetext"""
        response = await self.call_api(
            "editMessageText", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(Message | Literal[True]).validate_python(response)

    async def edit_message_caption(
        self, **kwargs: Unpack[params.EditMessageCaptionParams]
    ) -> Message | Literal[True]:
        """https://core.telegram.org/bots/api#editmessagecaption"""
        response = await self.call_api(
            "editMessageCaption", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(Message | Literal[True]).validate_python(response)

    async def edit_message_media(
        self, **kwargs: Unpack[params.EditMessageMediaParams]
    ) -> Message | Literal[True]:
        """https://core.telegram.org/bots/api#editmessagemedia"""
        response = await self.call_api(
            "editMessageMedia", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(Message | Literal[True]).validate_python(response)

    async def edit_message_live_location(
        self, **kwargs: Unpack[params.EditMessageLiveLocationParams]
    ) -> Message | Literal[True]:
        """https://core.telegram.org/bots/api#editmessagelivelocation"""
        response = await self.call_api(
            "editMessageLiveLocation",
            **{k: v for k, v in kwargs.items() if v is not None},
        )
        return _type_adapter(Message | Literal[True]).validate_python(response)

    async def stop_message_live_location(
        self, **kwargs: Unpack[params.StopMessageLiveLocationParams]
    ) -> Message | Literal[True]:
        """https://core.telegram.org/bots/api#stopmessagelivelocation"""
        response = await self.call_api(
            "stopMessageLiveLocation",
            **{k: v for k, v in kwargs.items() if v is not None},
        )
        return _type_adapter(Message | Literal[True]).validate_python(response)

    async def edit_message_checklist(
        self, **kwargs: Unpack[params.EditMessageChecklistParams]
    ) -> Message:
        """https://core.telegram.org/bots/api#editmessagechecklist"""
        response = await self.call_api(
            "editMessageChecklist", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return Message.model_validate(response)

    async def edit_message_widget_data(
        self, **kwargs: Unpack[params.EditMessageWidgetDataParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#editmessagewidgetdata"""
        response = await self.call_api(
            "editMessageWidgetData",
            **{k: v for k, v in kwargs.items() if v is not None},
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def edit_shared_widget_data(
        self, **kwargs: Unpack[params.EditSharedWidgetDataParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#editsharedwidgetdata"""
        response = await self.call_api(
            "editSharedWidgetData", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def edit_message_reply_markup(
        self, **kwargs: Unpack[params.EditMessageReplyMarkupParams]
    ) -> Message | Literal[True]:
        """https://core.telegram.org/bots/api#editmessagereplymarkup"""
        response = await self.call_api(
            "editMessageReplyMarkup",
            **{k: v for k, v in kwargs.items() if v is not None},
        )
        return _type_adapter(Message | Literal[True]).validate_python(response)

    async def stop_poll(self, **kwargs: Unpack[params.StopPollParams]) -> Poll:
        """https://core.telegram.org/bots/api#stoppoll"""
        response = await self.call_api(
            "stopPoll", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return Poll.model_validate(response)

    async def edit_ephemeral_message_text(
        self, **kwargs: Unpack[params.EditEphemeralMessageTextParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#editephemeralmessagetext"""
        response = await self.call_api(
            "editEphemeralMessageText",
            **{k: v for k, v in kwargs.items() if v is not None},
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def edit_ephemeral_message_media(
        self, **kwargs: Unpack[params.EditEphemeralMessageMediaParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#editephemeralmessagemedia"""
        response = await self.call_api(
            "editEphemeralMessageMedia",
            **{k: v for k, v in kwargs.items() if v is not None},
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def edit_ephemeral_message_caption(
        self, **kwargs: Unpack[params.EditEphemeralMessageCaptionParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#editephemeralmessagecaption"""
        response = await self.call_api(
            "editEphemeralMessageCaption",
            **{k: v for k, v in kwargs.items() if v is not None},
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def edit_ephemeral_message_reply_markup(
        self, **kwargs: Unpack[params.EditEphemeralMessageReplyMarkupParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#editephemeralmessagereplymarkup"""
        response = await self.call_api(
            "editEphemeralMessageReplyMarkup",
            **{k: v for k, v in kwargs.items() if v is not None},
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def approve_suggested_post(
        self, **kwargs: Unpack[params.ApproveSuggestedPostParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#approvesuggestedpost"""
        response = await self.call_api(
            "approveSuggestedPost", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def decline_suggested_post(
        self, **kwargs: Unpack[params.DeclineSuggestedPostParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#declinesuggestedpost"""
        response = await self.call_api(
            "declineSuggestedPost", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def delete_message(
        self, **kwargs: Unpack[params.DeleteMessageParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deletemessage"""
        response = await self.call_api("deleteMessage", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def delete_messages(
        self, **kwargs: Unpack[params.DeleteMessagesParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deletemessages"""
        response = await self.call_api("deleteMessages", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def delete_ephemeral_message(
        self, **kwargs: Unpack[params.DeleteEphemeralMessageParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deleteephemeralmessage"""
        response = await self.call_api("deleteEphemeralMessage", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def delete_message_reaction(
        self, **kwargs: Unpack[params.DeleteMessageReactionParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deletemessagereaction"""
        response = await self.call_api(
            "deleteMessageReaction",
            **{k: v for k, v in kwargs.items() if v is not None},
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def delete_all_message_reactions(
        self, **kwargs: Unpack[params.DeleteAllMessageReactionsParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deleteallmessagereactions"""
        response = await self.call_api(
            "deleteAllMessageReactions",
            **{k: v for k, v in kwargs.items() if v is not None},
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def send_sticker(self, **kwargs: Unpack[params.SendStickerParams]) -> Message:
        """https://core.telegram.org/bots/api#sendsticker"""
        response = await self.call_api(
            "sendSticker", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return Message.model_validate(response)

    async def get_sticker_set(
        self, **kwargs: Unpack[params.GetStickerSetParams]
    ) -> StickerSet:
        """https://core.telegram.org/bots/api#getstickerset"""
        response = await self.call_api("getStickerSet", **kwargs)
        return StickerSet.model_validate(response)

    async def get_custom_emoji_stickers(
        self, **kwargs: Unpack[params.GetCustomEmojiStickersParams]
    ) -> list[Sticker]:
        """https://core.telegram.org/bots/api#getcustomemojistickers"""
        response = await self.call_api("getCustomEmojiStickers", **kwargs)
        return _type_adapter(list[Sticker]).validate_python(response)

    async def upload_sticker_file(
        self, **kwargs: Unpack[params.UploadStickerFileParams]
    ) -> File:
        """https://core.telegram.org/bots/api#uploadstickerfile"""
        response = await self.call_api("uploadStickerFile", **kwargs)
        return File.model_validate(response)

    async def create_new_sticker_set(
        self, **kwargs: Unpack[params.CreateNewStickerSetParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#createnewstickerset"""
        response = await self.call_api(
            "createNewStickerSet", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def add_sticker_to_set(
        self, **kwargs: Unpack[params.AddStickerToSetParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#addstickertoset"""
        response = await self.call_api("addStickerToSet", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_sticker_position_in_set(
        self, **kwargs: Unpack[params.SetStickerPositionInSetParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setstickerpositioninset"""
        response = await self.call_api("setStickerPositionInSet", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def delete_sticker_from_set(
        self, **kwargs: Unpack[params.DeleteStickerFromSetParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deletestickerfromset"""
        response = await self.call_api("deleteStickerFromSet", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def replace_sticker_in_set(
        self, **kwargs: Unpack[params.ReplaceStickerInSetParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#replacestickerinset"""
        response = await self.call_api("replaceStickerInSet", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_sticker_emoji_list(
        self, **kwargs: Unpack[params.SetStickerEmojiListParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setstickeremojilist"""
        response = await self.call_api("setStickerEmojiList", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_sticker_keywords(
        self, **kwargs: Unpack[params.SetStickerKeywordsParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setstickerkeywords"""
        response = await self.call_api(
            "setStickerKeywords", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_sticker_mask_position(
        self, **kwargs: Unpack[params.SetStickerMaskPositionParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setstickermaskposition"""
        response = await self.call_api(
            "setStickerMaskPosition",
            **{k: v for k, v in kwargs.items() if v is not None},
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_sticker_set_title(
        self, **kwargs: Unpack[params.SetStickerSetTitleParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setstickersettitle"""
        response = await self.call_api("setStickerSetTitle", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_sticker_set_thumbnail(
        self, **kwargs: Unpack[params.SetStickerSetThumbnailParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setstickersetthumbnail"""
        response = await self.call_api(
            "setStickerSetThumbnail",
            **{k: v for k, v in kwargs.items() if v is not None},
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_custom_emoji_sticker_set_thumbnail(
        self, **kwargs: Unpack[params.SetCustomEmojiStickerSetThumbnailParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setcustomemojistickersetthumbnail"""
        response = await self.call_api(
            "setCustomEmojiStickerSetThumbnail",
            **{k: v for k, v in kwargs.items() if v is not None},
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def delete_sticker_set(
        self, **kwargs: Unpack[params.DeleteStickerSetParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#deletestickerset"""
        response = await self.call_api("deleteStickerSet", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def send_rich_message(
        self, **kwargs: Unpack[params.SendRichMessageParams]
    ) -> Message:
        """https://core.telegram.org/bots/api#sendrichmessage"""
        response = await self.call_api(
            "sendRichMessage", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return Message.model_validate(response)

    async def send_rich_message_draft(
        self, **kwargs: Unpack[params.SendRichMessageDraftParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#sendrichmessagedraft"""
        response = await self.call_api(
            "sendRichMessageDraft", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def answer_inline_query(
        self, **kwargs: Unpack[params.AnswerInlineQueryParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#answerinlinequery"""
        response = await self.call_api(
            "answerInlineQuery", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def send_invoice(self, **kwargs: Unpack[params.SendInvoiceParams]) -> Message:
        """https://core.telegram.org/bots/api#sendinvoice"""
        response = await self.call_api(
            "sendInvoice", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return Message.model_validate(response)

    async def create_invoice_link(
        self, **kwargs: Unpack[params.CreateInvoiceLinkParams]
    ) -> str:
        """https://core.telegram.org/bots/api#createinvoicelink"""
        response = await self.call_api(
            "createInvoiceLink", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(str).validate_python(response)

    async def answer_shipping_query(
        self, **kwargs: Unpack[params.AnswerShippingQueryParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#answershippingquery"""
        response = await self.call_api(
            "answerShippingQuery", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def answer_pre_checkout_query(
        self, **kwargs: Unpack[params.AnswerPreCheckoutQueryParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#answerprecheckoutquery"""
        response = await self.call_api(
            "answerPreCheckoutQuery",
            **{k: v for k, v in kwargs.items() if v is not None},
        )
        return _type_adapter(Literal[True]).validate_python(response)

    async def get_my_star_balance(self) -> StarAmount:
        """https://core.telegram.org/bots/api#getmystarbalance"""
        response = await self.call_api("getMyStarBalance")
        return StarAmount.model_validate(response)

    async def get_star_transactions(
        self, **kwargs: Unpack[params.GetStarTransactionsParams]
    ) -> StarTransactions:
        """https://core.telegram.org/bots/api#getstartransactions"""
        response = await self.call_api(
            "getStarTransactions", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return StarTransactions.model_validate(response)

    async def refund_star_payment(
        self, **kwargs: Unpack[params.RefundStarPaymentParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#refundstarpayment"""
        response = await self.call_api("refundStarPayment", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def edit_user_star_subscription(
        self, **kwargs: Unpack[params.EditUserStarSubscriptionParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#edituserstarsubscription"""
        response = await self.call_api("editUserStarSubscription", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def set_passport_data_errors(
        self, **kwargs: Unpack[params.SetPassportDataErrorsParams]
    ) -> Literal[True]:
        """https://core.telegram.org/bots/api#setpassportdataerrors"""
        response = await self.call_api("setPassportDataErrors", **kwargs)
        return _type_adapter(Literal[True]).validate_python(response)

    async def send_game(self, **kwargs: Unpack[params.SendGameParams]) -> Message:
        """https://core.telegram.org/bots/api#sendgame"""
        response = await self.call_api(
            "sendGame", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return Message.model_validate(response)

    async def set_game_score(
        self, **kwargs: Unpack[params.SetGameScoreParams]
    ) -> Message | Literal[True]:
        """https://core.telegram.org/bots/api#setgamescore"""
        response = await self.call_api(
            "setGameScore", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(Message | Literal[True]).validate_python(response)

    async def get_game_high_scores(
        self, **kwargs: Unpack[params.GetGameHighScoresParams]
    ) -> list[GameHighScore]:
        """https://core.telegram.org/bots/api#getgamehighscores"""
        response = await self.call_api(
            "getGameHighScores", **{k: v for k, v in kwargs.items() if v is not None}
        )
        return _type_adapter(list[GameHighScore]).validate_python(response)
