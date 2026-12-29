from typing import Self, Literal
from collections.abc import Sequence
from typing_extensions import override

from pydantic import validate_call

from .. import model
from .segment import MessageSegment
from ..exception import ApiNotAvailable


class Reply(MessageSegment):
    type = "reply"

    @validate_call
    def __init__(
        self,
        message_id: int,
        *,
        chat_id: int | str | None = None,
        allow_sending_without_reply: bool | None = None,
        quote: str | None = None,
        quote_position: int | None = None,
        ephemeral_message_id: int | None = None,
        quote_parse_mode: model.ParseMode | None = None,
        quote_entities: list[model.MessageEntity] | None = None,
        quote_rich_texts: list[model.RichText] | None = None,
        checklist_task_id: int | None = None,
        poll_option_id: str | None = None,
    ):
        self.message_id = message_id
        self.chat_id = chat_id
        self.allow_sending_without_reply = allow_sending_without_reply
        self.quote = quote
        self.quote_position = quote_position
        self.ephemeral_message_id = ephemeral_message_id
        self.quote_parse_mode = quote_parse_mode
        self.quote_entities = quote_entities
        self.quote_rich_texts = quote_rich_texts
        self.checklist_task_id = checklist_task_id
        self.poll_option_id = poll_option_id


class Location(MessageSegment):
    type = "location"

    def __init__(
        self,
        latitude: float,
        longitude: float,
        *,
        horizontal_accuracy: float | None = None,
        live_period: int | None = None,
        heading: int | None = None,
        proximity_alert_radius: int | None = None,
    ):
        self.latitude = latitude
        self.longitude = longitude
        self.horizontal_accuracy = horizontal_accuracy
        self.live_period = live_period
        self.heading = heading
        self.proximity_alert_radius = proximity_alert_radius

    @classmethod
    def from_telegram(cls, location: model.Location) -> Self:
        return cls(
            location.latitude,
            location.longitude,
            horizontal_accuracy=location.horizontal_accuracy,
            live_period=location.live_period,
            heading=location.heading,
            proximity_alert_radius=location.proximity_alert_radius,
        )


class Venue(MessageSegment):
    type = "venue"

    def __init__(
        self,
        latitude: float,
        longitude: float,
        title: str,
        address: str,
        *,
        foursquare_id: str | None = None,
        foursquare_type: str | None = None,
        google_place_id: str | None = None,
        google_place_type: str | None = None,
    ):
        self.latitude = latitude
        self.longitude = longitude
        self.title = title
        self.address = address
        self.foursquare_id = foursquare_id
        self.foursquare_type = foursquare_type
        self.google_place_id = google_place_id
        self.google_place_type = google_place_type

    @classmethod
    def from_telegram(cls, venue: model.Venue) -> Self:
        return cls(
            venue.location.latitude,
            venue.location.longitude,
            venue.title,
            venue.address,
            foursquare_id=venue.foursquare_id,
            foursquare_type=venue.foursquare_type,
            google_place_id=venue.google_place_id,
            google_place_type=venue.google_place_type,
        )


class Contact(MessageSegment):
    type = "contact"

    def __init__(
        self,
        phone_number: str,
        first_name: str,
        last_name: str | None = None,
        vcard: str | None = None,
    ):
        self.phone_number = phone_number
        self.first_name = first_name
        self.last_name = last_name
        self.vcard = vcard

    @classmethod
    def from_telegram(cls, contact: model.Contact) -> Self:
        return cls(
            contact.phone_number, contact.first_name, contact.last_name, contact.vcard
        )


class Poll(MessageSegment):
    type = "poll"

    @validate_call
    def __init__(
        self,
        question: str,
        options: Sequence[str | model.PollOption | model.InputPollOption],
        *,
        is_anonymous: bool | None = None,
        poll_type: Literal["quiz", "regular"] | None = None,
        allows_multiple_answers: bool | None = None,
        correct_option_ids: list[int] | None = None,
        explanation: str | None = None,
        open_period: int | None = None,
        close_date: int | None = None,
    ):
        self.question = question
        self.options = [
            model.InputPollOption(text=option) if isinstance(option, str) else option
            for option in options
        ]
        self.is_anonymous = is_anonymous
        self.poll_type = poll_type
        self.allows_multiple_answers = allows_multiple_answers
        self.correct_option_ids = correct_option_ids
        self.explanation = explanation
        self.open_period = open_period
        self.close_date = close_date

    @classmethod
    def from_telegram(cls, poll: model.Poll) -> Self:
        return cls(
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

    @override
    def send_params(self) -> dict[str, object]:
        params = super().send_params()
        params["options"] = [
            model.InputPollOption(text=option.text, text_entities=option.text_entities)
            if isinstance(option, model.PollOption)
            else option
            for option in self.options
        ]
        if self.poll_type is not None:
            params["type"] = params.pop("poll_type")
        return params


class Dice(MessageSegment):
    type = "dice"

    def __init__(
        self,
        emoji: Literal["🎲", "🎯", "🏀", "⚽", "🎳", "🎰"] = "🎲",
        *,
        value: int | None = None,
    ):
        self.emoji = emoji
        self.value = value

    @override
    def send_params(self) -> dict[str, object]:
        return {"emoji": self.emoji}


class ChatAction(MessageSegment):
    type = "chat_action"

    def __init__(
        self,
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
    ):
        self.action = action


class Game(MessageSegment):
    type = "game"

    @validate_call
    def __init__(self, game: str | model.Game):
        self.game = game

    @override
    def send_params(self) -> dict[str, object]:
        if not isinstance(self.game, str):
            raise ApiNotAvailable
        return {"game_short_name": self.game}


class Invoice(MessageSegment):
    type = "invoice"

    @validate_call
    def __init__(self, invoice: model.Invoice | model.InputInvoiceMessageContent):
        self.invoice = invoice

    @override
    def send_params(self) -> dict[str, object]:
        if isinstance(self.invoice, model.Invoice):
            raise ApiNotAvailable
        return self.invoice.model_dump(exclude_none=True)


class Widget(MessageSegment):
    type = "widget"

    def __init__(
        self,
        html: str,
        *,
        width: int | None = None,
        height: int | None = None,
        public_data: str | None = None,
        chat_data: str | None = None,
    ):
        self.html = html
        self.width = width
        self.height = height
        self.public_data = public_data
        self.chat_data = chat_data

    @classmethod
    def from_telegram(cls, widget: model.Widget) -> Self:
        return cls(
            widget.html,
            width=widget.width,
            height=widget.height,
            public_data=widget.public_data,
            chat_data=widget.chat_data,
        )


class SharedWidget(MessageSegment):
    type = "shared_widget"

    def __init__(self, widget_id: str, chat_data: str | None = None):
        self.widget_id = widget_id
        self.chat_data = chat_data


class PaidMedia(MessageSegment):
    type = "paid_media"

    @validate_call
    def __init__(
        self,
        star_count: int,
        media: list[model.InputPaidMedia] | list[model.PaidMedia],
        payload: str | None = None,
    ):
        self.star_count = star_count
        self.media = media
        self.payload = payload

    @override
    def send_params(self) -> dict[str, object]:
        if any(isinstance(item, model.PaidMedia) for item in self.media):
            raise ApiNotAvailable
        return super().send_params()


class Checklist(MessageSegment):
    type = "checklist"

    @validate_call
    def __init__(self, checklist: model.InputChecklist | model.Checklist):
        self.checklist = checklist


class RichMessage(MessageSegment):
    type = "rich_message"

    @validate_call
    def __init__(self, rich_message: model.RichMessage | model.InputRichMessage):
        self.rich_message = rich_message

    @override
    def __str__(self) -> str:
        if isinstance(self.rich_message, model.InputRichMessage):
            if self.rich_message.html:
                return self.rich_message.html
            if self.rich_message.markdown:
                return self.rich_message.markdown
        return _rich_text(self.rich_message.model_dump(exclude_none=True))

    def __repr__(self) -> str:
        return str(self)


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


class Story(MessageSegment):
    type = "story"

    def __init__(self, story: model.Story):
        self.story = model.Story.model_validate(story)


class Giveaway(MessageSegment):
    type = "giveaway"

    def __init__(self, giveaway: model.Giveaway):
        self.giveaway = model.Giveaway.model_validate(giveaway)


class GiveawayWinners(MessageSegment):
    type = "giveaway_winners"

    def __init__(self, giveaway_winners: model.GiveawayWinners):
        self.giveaway_winners = model.GiveawayWinners.model_validate(giveaway_winners)
