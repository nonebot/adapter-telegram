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

        spoiler = source.has_media_spoiler
        above = source.show_caption_above_media
        # 优先使用动图、动态照片和场所，跳过 Telegram 同时提供的兼容字段。
        if animation := source.animation:
            message.append(
                Animation(
                    animation.file_id,
                    thumbnail=_file_id(animation.thumbnail),
                    width=animation.width,
                    height=animation.height,
                    duration=animation.duration,
                    has_spoiler=spoiler,
                    show_caption_above_media=above,
                )
            )
        elif live := source.live_photo:
            photos = live.photo or source.photo
            message.append(
                LivePhoto(
                    live.file_id,
                    photos[-1].file_id if photos else None,
                    has_spoiler=spoiler,
                    show_caption_above_media=above,
                )
            )
        elif photos := source.photo:
            message.append(
                Photo(
                    photos[-1].file_id,
                    has_spoiler=spoiler,
                    show_caption_above_media=above,
                )
            )
        elif video := source.video:
            message.append(
                Video(
                    video.file_id,
                    thumbnail=_file_id(video.thumbnail),
                    cover=video.cover[-1].file_id if video.cover else None,
                    start_timestamp=video.start_timestamp,
                    width=video.width,
                    height=video.height,
                    duration=video.duration,
                    has_spoiler=spoiler,
                    show_caption_above_media=above,
                )
            )
        elif audio := source.audio:
            message.append(
                Audio(
                    audio.file_id,
                    thumbnail=_file_id(audio.thumbnail),
                    duration=audio.duration,
                    performer=audio.performer,
                    title=audio.title,
                )
            )
        elif doc := source.document:
            message.append(Document(doc.file_id, thumbnail=_file_id(doc.thumbnail)))
        elif voice := source.voice:
            message.append(Voice(voice.file_id, duration=voice.duration))
        elif sticker := source.sticker:
            message.append(Sticker(sticker.file_id, emoji=sticker.emoji))
        elif note := source.video_note:
            message.append(
                VideoNote(
                    note.file_id,
                    thumbnail=_file_id(note.thumbnail),
                    duration=note.duration,
                    length=note.length,
                )
            )
        elif venue := source.venue:
            message.append(
                Venue(
                    venue.location.latitude,
                    venue.location.longitude,
                    venue.title,
                    venue.address,
                    foursquare_id=venue.foursquare_id,
                    foursquare_type=venue.foursquare_type,
                    google_place_id=venue.google_place_id,
                    google_place_type=venue.google_place_type,
                )
            )
        elif location := source.location:
            message.append(Location(**location.model_dump()))
        elif contact := source.contact:
            message.append(
                Contact(
                    contact.phone_number,
                    contact.first_name,
                    contact.last_name,
                    contact.vcard,
                )
            )
        elif dice := source.dice:
            message.append(Dice(dice.emoji, value=dice.value))
        elif rich := source.rich_message:
            message.append(RichMessage(rich))
        elif paid := source.paid_media:
            message.append(PaidMedia(paid.star_count, paid.paid_media))
        elif widget := source.widget:
            message.append(
                Widget(
                    widget.html,
                    width=widget.width,
                    height=widget.height,
                    public_data=widget.public_data,
                    chat_data=widget.chat_data,
                )
            )
        elif checklist := source.checklist:
            message.append(Checklist(checklist))
        elif poll := source.poll:
            message.append(
                Poll(
                    poll.question,
                    poll.options,
                    poll_type=poll.type,
                    is_anonymous=poll.is_anonymous,
                    allows_multiple_answers=poll.allows_multiple_answers,
                    correct_option_ids=poll.correct_option_ids,
                    explanation=poll.explanation,
                    open_period=poll.open_period,
                    close_date=poll.close_date,
                )
            )
        elif game := source.game:
            message.append(Game(game))
        elif invoice := source.invoice:
            message.append(Invoice(invoice))
        elif story := source.story:
            message.append(Story(story))
        elif giveaway := source.giveaway:
            message.append(Giveaway(giveaway))
        elif winners := source.giveaway_winners:
            message.append(GiveawayWinners(winners))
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


def _file_id(photo: model.PhotoSize | None) -> str | None:
    return photo.file_id if photo else None
