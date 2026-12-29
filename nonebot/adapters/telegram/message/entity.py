from collections.abc import Iterable
from typing_extensions import override

from ..model import User, MessageEntity
from .segment import MessageSegment


class Entity(MessageSegment):
    __match_args__: tuple[str, ...] = ("text",)

    def __init__(self, text: str, *, nested: list[MessageEntity] | None = None):
        self.text = text
        self.nested = [MessageEntity.model_validate(item) for item in nested or ()]

    @override
    def is_text(self) -> bool:
        return True

    @override
    def __str__(self) -> str:
        return self.text

    def __repr__(self) -> str:
        return self.text

    @staticmethod
    def from_telegram_entities(
        text: str, entities: list[MessageEntity] | None
    ) -> list["Entity"]:
        if not entities:
            return [Text(text)]
        encoded = text.encode("utf-16-le")
        result: list[Entity] = []
        outer = end = 0
        for raw in sorted(entities, key=lambda e: (e.offset, -e.length)):
            start = raw.offset
            if start < end:
                # 嵌套格式相对外层段记录，前面的文本增删时只需移动外层段。
                result[-1].nested.append(
                    raw.model_copy(update={"offset": start - outer})
                )
                continue
            if start > end:
                result.append(Text(encoded[end * 2 : start * 2].decode("utf-16-le")))
            outer = start
            end = start + raw.length
            data = raw.model_dump(
                exclude={"type", "offset", "length"}, exclude_none=True
            )
            data["text"] = encoded[start * 2 : end * 2].decode("utf-16-le")
            result.append(Entity._validate({"type": raw.type, "data": data}))
        if end * 2 < len(encoded):
            result.append(Text(encoded[end * 2 :].decode("utf-16-le")))
        return result

    @staticmethod
    def build_telegram_entities(
        entities: Iterable["Entity"],
    ) -> list[MessageEntity] | None:
        result = []
        offset = 0
        for entity in entities:
            length = len(entity.text.encode("utf-16-le")) // 2
            if not isinstance(entity, Text):
                result.append(
                    MessageEntity.model_validate(
                        {
                            "type": entity.type,
                            "offset": offset,
                            "length": length,
                            **{
                                k: v
                                for k, v in entity.data.items()
                                if k not in {"text", "nested"}
                            },
                        }
                    )
                )
            for nested in entity.nested:
                result.append(
                    nested.model_copy(update={"offset": offset + nested.offset})
                )
            offset += length
        return result or None


class Text(Entity):
    type = "text"


class Mention(Entity):
    type = "mention"


class Hashtag(Entity):
    type = "hashtag"


class Cashtag(Entity):
    type = "cashtag"


class BotCommand(Entity):
    type = "bot_command"


class Url(Entity):
    type = "url"


class Email(Entity):
    type = "email"


class PhoneNumber(Entity):
    type = "phone_number"


class BankCardNumber(Entity):
    type = "bank_card_number"


class TonAddress(Entity):
    type = "ton_address"


class DateTime(Entity):
    type = "date_time"

    def __init__(
        self,
        text: str,
        unix_time: int,
        date_time_format: str | None = None,
        *,
        nested: list[MessageEntity] | None = None,
    ):
        super().__init__(text, nested=nested)
        self.unix_time = unix_time
        self.date_time_format = date_time_format


class Bold(Entity):
    type = "bold"


class Italic(Entity):
    type = "italic"


class Underline(Entity):
    type = "underline"


class Strikethrough(Entity):
    type = "strikethrough"


class Spoiler(Entity):
    type = "spoiler"


class Blockquote(Entity):
    type = "blockquote"


class ExpandableBlockquote(Entity):
    type = "expandable_blockquote"


class Code(Entity):
    type = "code"


class Pre(Entity):
    type = "pre"

    def __init__(
        self,
        text: str,
        language: str | None = None,
        *,
        nested: list[MessageEntity] | None = None,
    ):
        super().__init__(text, nested=nested)
        self.language = language


class TextLink(Entity):
    type = "text_link"

    def __init__(
        self, text: str, url: str, *, nested: list[MessageEntity] | None = None
    ):
        super().__init__(text, nested=nested)
        self.url = url


class TextMention(Entity):
    type = "text_mention"

    def __init__(
        self, text: str, user: User, *, nested: list[MessageEntity] | None = None
    ):
        super().__init__(text, nested=nested)
        self.user = User.model_validate(user)


class CustomEmoji(Entity):
    type = "custom_emoji"

    def __init__(
        self,
        text: str,
        custom_emoji_id: str,
        *,
        nested: list[MessageEntity] | None = None,
    ):
        super().__init__(text, nested=nested)
        self.custom_emoji_id = custom_emoji_id
