from copy import deepcopy
from typing import Any, Literal, TypeVar
from collections.abc import Iterable, Sequence
from typing_extensions import override

from nonebot.adapters import Message as BaseMessage
from nonebot.adapters import MessageSegment as BaseMessageSegment

from .model import (
    User,
    RichText,
    InputFile,
    LabeledPrice,
    MessageEntity,
    InputChecklist,
    InputPaidMedia,
    InputPollOption,
    InputRichMessage,
)

TMS = TypeVar("TMS", bound="MessageSegment")


def _rich_text(value: object, separator: str = "") -> str:
    if isinstance(value, str):
        return value
    if isinstance(value, list):
        return separator.join(_rich_text(item, separator) for item in value)
    if not isinstance(value, dict):
        return ""
    parts = []
    for key in (
        "summary",
        "label",
        "text",
        "alternative_text",
        "expression",
        "button",
        "blocks",
        "items",
        "cells",
        "buttons",
        "caption",
        "credit",
    ):
        if key in value:
            text = _rich_text(
                value[key], "\n" if key in {"blocks", "items", "cells"} else ""
            )
            if text:
                parts.append(text)
    return "\n".join(parts)


class MessageSegment(BaseMessageSegment):
    """
    telegram 协议 MessageSegment 适配。具体方法参考协议消息段类型或源码。
    """

    @classmethod
    @override
    def get_message_class(cls) -> type["Message"]:
        return Message

    @override
    def __str__(self) -> str:
        if self.type == "rich_message":
            rich = self.data["rich_message"]
            if isinstance(rich, InputRichMessage):
                return rich.html or rich.markdown or _rich_text(rich.model_dump())
            return _rich_text(rich)
        if self.is_text():
            return self.data.get("text", "")
        return ""

    def __repr__(self) -> str:
        if self.is_text():
            return self.data.get("text", "")
        if self.type == "rich_message":
            return str(self)
        params = ", ".join(
            f"{key}=<file {value[0]}>"
            if isinstance(value, tuple)
            else f"{key}={'<bytes>' if isinstance(value, bytes) else value}"
            for key, value in self.data.items()
            if value is not None
        )
        return f"[{self.type}{':' if params else ''}{params}]"

    @override
    def is_text(self) -> bool:
        return False

    @staticmethod
    def location(
        latitude: float,
        longitude: float,
        horizontal_accuracy: float | None = None,
        live_period: int | None = None,
        heading: int | None = None,
        proximity_alert_radius: int | None = None,
    ) -> "MessageSegment":
        return MessageSegment(
            "location",
            {
                "latitude": latitude,
                "longitude": longitude,
                "horizontal_accuracy": horizontal_accuracy,
                "live_period": live_period,
                "heading": heading,
                "proximity_alert_radius": proximity_alert_radius,
            },
        )

    @staticmethod
    def venue(
        latitude: float,
        longitude: float,
        title: str,
        address: str,
        foursquare_id: str | None = None,
        foursquare_type: str | None = None,
        google_place_id: str | None = None,
        google_place_type: str | None = None,
    ) -> "MessageSegment":
        return MessageSegment(
            "venue",
            {
                "latitude": latitude,
                "longitude": longitude,
                "title": title,
                "address": address,
                "foursquare_id": foursquare_id,
                "foursquare_type": foursquare_type,
                "google_place_id": google_place_id,
                "google_place_type": google_place_type,
            },
        )

    @staticmethod
    def poll(
        question: str,
        options: Sequence[str | InputPollOption],
        is_anonymous: bool | None = None,
        type: str | None = None,
        allows_multiple_answers: bool | None = None,
        correct_option_ids: list[int] | None = None,
        explanation: str | None = None,
        open_period: int | None = None,
        close_date: int | None = None,
    ) -> "MessageSegment":
        return MessageSegment(
            "poll",
            {
                "question": question,
                "options": [
                    InputPollOption(text=option) if isinstance(option, str) else option
                    for option in options
                ],
                "is_anonymous": is_anonymous,
                "type": type,
                "allows_multiple_answers": allows_multiple_answers,
                "correct_option_ids": correct_option_ids,
                "explanation": explanation,
                "open_period": open_period,
                "close_date": close_date,
            },
        )

    @staticmethod
    def dice(
        emoji: Literal["🎲", "🎯", "🏀", "⚽", "🎳", "🎰"] = "🎲",
    ) -> "MessageSegment":
        return MessageSegment("dice", {"emoji": emoji})

    @staticmethod
    def chat_action(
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
    ) -> "MessageSegment":
        """
        仅发送，用于提醒用户机器人正在准备什么
        """
        return MessageSegment("chat_action", {"action": action})

    @staticmethod
    def invoice(
        title: str,
        description: str,
        payload: str,
        currency: str,
        prices: list[LabeledPrice],
        provider_token: str | None = None,
    ) -> "MessageSegment":
        return MessageSegment(
            "invoice",
            {
                "title": title,
                "description": description,
                "payload": payload,
                "currency": currency,
                "prices": prices,
                "provider_token": provider_token,
            },
        )

    @staticmethod
    def contact(
        phone_number: str,
        first_name: str,
        last_name: str | None = None,
        vcard: str | None = None,
    ) -> "MessageSegment":
        return MessageSegment(
            "contact",
            {
                "phone_number": phone_number,
                "first_name": first_name,
                "last_name": last_name,
                "vcard": vcard,
            },
        )

    @staticmethod
    def game(game_short_name: str) -> "MessageSegment":
        return MessageSegment("game", {"game_short_name": game_short_name})

    @staticmethod
    def rich_message(rich_message: InputRichMessage) -> "MessageSegment":
        return MessageSegment("rich_message", {"rich_message": rich_message})

    @staticmethod
    def widget(
        html: str, width: int | None = None, height: int | None = None
    ) -> "MessageSegment":
        return MessageSegment(
            "widget", {"html": html, "width": width, "height": height}
        )

    @staticmethod
    def shared_widget(widget_id: str, chat_data: str | None = None) -> "MessageSegment":
        return MessageSegment(
            "shared_widget", {"widget_id": widget_id, "chat_data": chat_data}
        )

    @staticmethod
    def paid_media(
        star_count: int, media: list[InputPaidMedia], payload: str | None = None
    ) -> "MessageSegment":
        return MessageSegment(
            "paid_media", {"star_count": star_count, "media": media, "payload": payload}
        )

    @staticmethod
    def checklist(checklist: InputChecklist) -> "MessageSegment":
        return MessageSegment("checklist", {"checklist": checklist})


class Reply(MessageSegment):
    @staticmethod
    def reply(
        message_id: int,
        chat_id: int | str | None = None,
        allow_sending_without_reply: bool | None = None,
        quote: str | None = None,
        quote_position: int | None = None,
        *,
        ephemeral_message_id: int | None = None,
        quote_parse_mode: str | None = None,
        quote_entities: list[MessageEntity] | None = None,
        quote_rich_texts: list[RichText] | None = None,
        checklist_task_id: int | None = None,
        poll_option_id: str | None = None,
    ):
        return Reply(
            "reply",
            {
                "message_id": message_id,
                "chat_id": chat_id,
                "allow_sending_without_reply": allow_sending_without_reply,
                "quote": quote,
                "quote_position": quote_position,
                "ephemeral_message_id": ephemeral_message_id,
                "quote_parse_mode": quote_parse_mode,
                "quote_entities": quote_entities,
                "quote_rich_texts": quote_rich_texts,
                "checklist_task_id": checklist_task_id,
                "poll_option_id": poll_option_id,
            },
        )


class Entity(MessageSegment):
    @override
    def is_text(self) -> bool:
        return True

    @staticmethod
    def text(text: str):
        """
        纯文本
        """
        return Entity("text", {"text": text})

    @staticmethod
    def mention(text: str):
        return Entity("mention", {"text": text})

    @staticmethod
    def hashtag(text: str):
        return Entity("hashtag", {"text": text})

    @staticmethod
    def cashtag(text: str):
        return Entity("cashtag", {"text": text})

    @staticmethod
    def bot_command(text: str):
        return Entity("bot_command", {"text": text})

    @staticmethod
    def url(text: str):
        return Entity("url", {"text": text})

    @staticmethod
    def email(text: str):
        return Entity("email", {"text": text})

    @staticmethod
    def phone_number(text: str):
        return Entity("phone_number", {"text": text})

    @staticmethod
    def bank_card_number(text: str):
        return Entity("bank_card_number", {"text": text})

    @staticmethod
    def ton_address(text: str):
        return Entity("ton_address", {"text": text})

    @staticmethod
    def date_time(text: str, unix_time: int, date_time_format: str | None = None):
        return Entity(
            "date_time",
            {
                "text": text,
                "unix_time": unix_time,
                "date_time_format": date_time_format,
            },
        )

    @staticmethod
    def bold(text: str):
        return Entity("bold", {"text": text})

    @staticmethod
    def italic(text: str):
        return Entity("italic", {"text": text})

    @staticmethod
    def underline(text: str):
        return Entity("underline", {"text": text})

    @staticmethod
    def strikethrough(text: str):
        return Entity("strikethrough", {"text": text})

    @staticmethod
    def spoiler(text: str):
        return Entity("spoiler", {"text": text})

    @staticmethod
    def blockquote(text: str):
        return Entity("blockquote", {"text": text})

    @staticmethod
    def expandable_blockquote(text: str):
        return Entity("expandable_blockquote", {"text": text})

    @staticmethod
    def code(text: str):
        return Entity("code", {"text": text})

    @staticmethod
    def pre(text: str, language: str) -> "Entity":
        return Entity("pre", {"text": text, "language": language})

    @staticmethod
    def text_link(text: str, url: str) -> "Entity":
        return Entity("text_link", {"text": text, "url": url})

    @staticmethod
    def text_mention(text: str, user: User) -> "Entity":
        return Entity("text_mention", {"text": text, "user": user})

    @staticmethod
    def custom_emoji(text: str, custom_emoji_id: str) -> "Entity":
        return Entity(
            "custom_emoji", {"text": text, "custom_emoji_id": custom_emoji_id}
        )

    @staticmethod
    def from_telegram_entities(
        text: str, entities: list[dict[str, Any]]
    ) -> list["Entity"]:
        if not entities:
            return [Entity.text(text)]
        encoded = text.encode("utf-16-le")
        result: list[Entity] = []
        outer = end = 0
        for raw in sorted(entities, key=lambda e: (e["offset"], -e["length"])):
            start = raw["offset"]
            if start < end:
                # Telegram permits nested formatting. Keep it relative to its
                # enclosing segment so that text and command offsets stay unique.
                nested = MessageEntity.model_validate({**raw, "offset": start - outer})
                result[-1].data.setdefault("nested", []).append(nested)
                continue
            if start > end:
                result.append(
                    Entity.text(encoded[end * 2 : start * 2].decode("utf-16-le"))
                )
            outer = start
            end = start + raw["length"]
            data = {
                k: v for k, v in raw.items() if k not in {"type", "offset", "length"}
            }
            if "user" in data:
                data["user"] = User.model_validate(data["user"])
            data["text"] = encoded[start * 2 : end * 2].decode("utf-16-le")
            result.append(Entity(raw["type"], data))
        if end * 2 < len(encoded):
            result.append(Entity.text(encoded[end * 2 :].decode("utf-16-le")))
        return result

    @staticmethod
    def build_telegram_entities(
        entities: Iterable["Entity"],
    ) -> list[MessageEntity] | None:
        result = []
        offset = 0
        for entity in entities:
            length = len(str(entity).encode("utf-16-le")) // 2
            if entity.type != "text":
                data = {
                    k: v for k, v in entity.data.items() if k not in {"text", "nested"}
                }
                result.append(
                    MessageEntity.model_validate(
                        {
                            **data,
                            "type": entity.type,
                            "offset": offset,
                            "length": length,
                        }
                    )
                )
                for nested in entity.data.get("nested", []):
                    result.append(
                        nested.model_copy(update={"offset": offset + nested.offset})
                    )
            offset += length
        return result or None


class File(MessageSegment):
    @staticmethod
    def live_photo(
        file: str | InputFile,
        photo: str | InputFile,
        has_spoiler: bool | None = None,
    ) -> "MessageSegment":
        return File(
            "live_photo", {"file": file, "photo": photo, "has_spoiler": has_spoiler}
        )

    @staticmethod
    def photo(
        file: str | InputFile, has_spoiler: bool | None = None
    ) -> "MessageSegment":
        return File("photo", {"file": file, "has_spoiler": has_spoiler})

    @staticmethod
    def voice(file: str | InputFile) -> "MessageSegment":
        return File("voice", {"file": file})

    @staticmethod
    def animation(
        file: str | InputFile,
        thumbnail: str | InputFile | None = None,
        has_spoiler: bool | None = None,
    ) -> "MessageSegment":
        return File(
            "animation",
            {"file": file, "thumbnail": thumbnail, "has_spoiler": has_spoiler},
        )

    @staticmethod
    def audio(
        file: str | InputFile,
        thumbnail: str | InputFile | None = None,
    ) -> "MessageSegment":
        return File("audio", {"file": file, "thumbnail": thumbnail})

    @staticmethod
    def document(
        file: str | InputFile,
        thumbnail: str | InputFile | None = None,
    ) -> "MessageSegment":
        return File("document", {"file": file, "thumbnail": thumbnail})

    @staticmethod
    def video(
        file: str | InputFile,
        thumbnail: str | InputFile | None = None,
        has_spoiler: bool | None = None,
        *,
        cover: str | InputFile | None = None,
        start_timestamp: int | None = None,
    ) -> "MessageSegment":
        return File(
            "video",
            {
                "file": file,
                "thumbnail": thumbnail,
                "has_spoiler": has_spoiler,
                "cover": cover,
                "start_timestamp": start_timestamp,
            },
        )


class UnCombinFile(File):
    @staticmethod
    def sticker(file: str | InputFile) -> "MessageSegment":
        return UnCombinFile("sticker", {"file": file})

    @staticmethod
    def video_note(
        file: str | InputFile,
        thumbnail: str | InputFile | None = None,
    ) -> "MessageSegment":
        """
        不支持 URL
        """
        return UnCombinFile("video_note", {"file": file, "thumbnail": thumbnail})


class Message(BaseMessage[TMS]):
    def __repr__(self) -> str:
        return "".join(repr(seg) for seg in self)

    @classmethod
    @override
    def get_segment_class(cls) -> type["MessageSegment"]:
        return MessageSegment

    @staticmethod
    @override
    def _construct(msg: str) -> Iterable[MessageSegment]:
        yield Entity.text(msg)

    @override
    def extract_plain_text(self) -> str:
        return str(self)

    @classmethod
    def model_validate(
        cls: type["Message[MessageSegment]"], obj: dict[str, Any]
    ) -> "Message[MessageSegment]":
        segments: list[MessageSegment] = []
        if obj.get("text") is not None:
            segments.extend(
                Entity.from_telegram_entities(obj["text"], obj.get("entities") or [])
            )
        elif obj.get("caption") is not None:
            segments.extend(
                Entity.from_telegram_entities(
                    obj["caption"], obj.get("caption_entities") or []
                )
            )

        # Telegram includes document, photo and location as compatibility
        # fields for animation, live_photo and venue respectively.
        for key in (
            "animation",
            "live_photo",
            "venue",
            "photo",
            "voice",
            "audio",
            "document",
            "video",
            "sticker",
            "video_note",
            "rich_message",
            "paid_media",
            "story",
            "widget",
            "checklist",
            "contact",
            "dice",
            "game",
            "poll",
            "location",
            "invoice",
            "giveaway",
            "giveaway_winners",
        ):
            value = obj.get(key)
            if value is None:
                continue
            if key == "photo":
                segment = File(key, {"file": value[-1]["file_id"]})
            elif key == "live_photo":
                segment = File(key, {"file": value["file_id"]})
                if photo := value.get("photo") or obj.get("photo"):
                    segment.data["photo"] = photo[-1]["file_id"]
            elif key == "video":
                segment = File(key, {"file": value["file_id"]})
                if cover := value.get("cover"):
                    segment.data["cover"] = cover[-1]["file_id"]
                if "start_timestamp" in value:
                    segment.data["start_timestamp"] = value["start_timestamp"]
            elif key in ("voice", "audio", "animation", "document"):
                segment = File(key, {"file": value["file_id"]})
            elif key in ("sticker", "video_note"):
                segment = UnCombinFile(key, {"file": value["file_id"]})
            elif key == "venue":
                data = value.copy()
                location = data.pop("location")
                segment = MessageSegment.venue(
                    location["latitude"], location["longitude"], **data
                )
            elif key in ("rich_message", "checklist"):
                segment = MessageSegment(key, {key: deepcopy(value)})
            else:
                segment = MessageSegment(key, deepcopy(value))
            if (
                isinstance(segment, File)
                and isinstance(value, dict)
                and value.get("thumbnail")
            ):
                segment.data["thumbnail"] = value["thumbnail"]["file_id"]
            if obj.get("has_media_spoiler"):
                segment.data["has_spoiler"] = True
            if obj.get("show_caption_above_media"):
                segment.data["show_caption_above_media"] = True
            segments.append(segment)
            break
        return cls(segments)
