from typing import Any, Self
from collections.abc import Iterable
from typing_extensions import override

from nonebot.adapters import Message as BaseMessage

from .. import model
from .misc import (
    Dice,
    Game,
    Poll,
    Reply,
    Story,
    Venue,
    Widget,
    Contact,
    Invoice,
    Giveaway,
    Location,
    Checklist,
    PaidMedia,
    RichMessage,
    SharedWidget,
    GiveawayWinners,
)
from .media import (
    Audio,
    Photo,
    Video,
    Voice,
    Sticker,
    Document,
    Animation,
    LivePhoto,
    VideoNote,
    AlbumMedia,
)
from .entity import Text, Entity
from .segment import MessageSegment
from ..exception import ApiNotAvailable


class Message(BaseMessage[MessageSegment]):
    def __repr__(self) -> str:
        return "".join(repr(seg) for seg in self)

    @classmethod
    @override
    def get_segment_class(cls) -> type[MessageSegment]:
        return MessageSegment

    @staticmethod
    @override
    def _construct(msg: str) -> Iterable[MessageSegment]:
        yield Text(msg)

    @override
    def extract_plain_text(self) -> str:
        return str(self)

    @classmethod
    def model_validate(cls, obj: dict[str, Any]) -> Self:
        """解析 Telegram 消息字典或 NoneBot 的 {type, data} 消息段。"""
        if "type" in obj:
            return cls._validate(obj)
        if obj.get("text") is not None:
            entities = [
                model.MessageEntity.model_validate(e) for e in obj.get("entities") or ()
            ]
            return cls(Entity.from_telegram_entities(obj["text"], entities))
        return cls.from_telegram(model.Message.model_validate(obj))

    @classmethod
    def from_telegram(cls, source: model.Message) -> Self:
        if source.text is not None:
            return cls(Entity.from_telegram_entities(source.text, source.entities))

        message = cls()
        if source.caption is not None:
            message.extend(
                Entity.from_telegram_entities(source.caption, source.caption_entities)
            )

        content = _parse_content(source)
        if content is not None:
            message.append(content)
        return message

    def to_api(
        self, media_group_caption_index: int = 0
    ) -> tuple[str, dict[str, object]]:
        """按消息组合选择 Telegram 方法，同时生成这次发送的参数。"""
        entities: list[Entity] = []
        content: list[MessageSegment] = []
        params: dict[str, object] = {}
        for segment in self:
            if isinstance(segment, Reply):
                if "reply_parameters" in params:
                    raise ApiNotAvailable
                params["reply_parameters"] = model.ReplyParameters.model_validate(
                    segment.data
                )
            elif isinstance(segment, Entity):
                entities.append(segment)
            else:
                content.append(segment)

        text = "".join(entity.text for entity in entities)
        formatted = Entity.build_telegram_entities(entities)
        if not content:
            params["text"] = text
            if formatted:
                params["entities"] = formatted
            return "send_message", params

        if len(content) == 1:
            segment = content[0]
            if isinstance(segment, Story | Giveaway | GiveawayWinners):
                raise ApiNotAvailable
            if entities:
                if not isinstance(
                    segment,
                    AlbumMedia | Animation | Voice | Widget | SharedWidget | PaidMedia,
                ):
                    raise ApiNotAvailable
                params["caption"] = text
                if formatted:
                    params["caption_entities"] = formatted
            params.update(segment.send_params())
            return f"send_{segment.type}", params

        album = []
        for segment in content:
            if not isinstance(segment, AlbumMedia):
                raise ApiNotAvailable
            album.append(segment.to_input_media())
        if entities:
            try:
                target = album[media_group_caption_index]
            except IndexError:
                target = album[0]
            target.caption = text
            target.caption_entities = formatted
        params["media"] = album
        return "send_media_group", params


def _parse_content(source: model.Message) -> MessageSegment | None:
    # Telegram 同时提供兼容字段，优先匹配 animation、live_photo 和 venue。
    if animation := source.animation:
        return Animation.from_telegram(animation, source)
    if live := source.live_photo:
        return LivePhoto.from_telegram(live, source)
    if photos := source.photo:
        return Photo.from_telegram(photos, source)
    if video := source.video:
        return Video.from_telegram(video, source)
    if audio := source.audio:
        return Audio.from_telegram(audio)
    if document := source.document:
        return Document.from_telegram(document)
    if voice := source.voice:
        return Voice(voice.file_id, duration=voice.duration)
    if sticker := source.sticker:
        return Sticker(sticker.file_id, emoji=sticker.emoji)
    if note := source.video_note:
        return VideoNote.from_telegram(note)
    if venue := source.venue:
        return Venue.from_telegram(venue)
    if location := source.location:
        return Location.from_telegram(location)
    if contact := source.contact:
        return Contact.from_telegram(contact)
    if dice := source.dice:
        return Dice(dice.emoji, value=dice.value)
    if rich := source.rich_message:
        return RichMessage(rich)
    if paid := source.paid_media:
        return PaidMedia(paid.star_count, paid.paid_media)
    if widget := source.widget:
        return Widget.from_telegram(widget)
    if checklist := source.checklist:
        return Checklist(checklist)
    if poll := source.poll:
        return Poll.from_telegram(poll)
    if game := source.game:
        return Game(game)
    if invoice := source.invoice:
        return Invoice(invoice)
    if story := source.story:
        return Story(story)
    if giveaway := source.giveaway:
        return Giveaway(giveaway)
    if winners := source.giveaway_winners:
        return GiveawayWinners(winners)
    return None
