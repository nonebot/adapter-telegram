from copy import deepcopy
import json
from pathlib import Path

import pytest

from nonebot.adapters.telegram.event import Event, PrivateMessageEvent
from nonebot.adapters.telegram.message import File, Entity, Message, MessageSegment

MESSAGE = {
    "message_id": 3,
    "date": 1,
    "chat": {"type": "private", "id": 42},
    "from": {"id": 42, "first_name": "Alice", "is_bot": False},
}
PHOTO = {"file_id": "pic", "file_unique_id": "p", "width": 128, "height": 64}
VIDEO = {**PHOTO, "file_id": "clip", "file_unique_id": "v", "duration": 3}


def test_message_model_validate():
    updates = json.loads(Path(__file__).with_name("updates.json").read_text("utf8"))
    parsed = Event.parse_event(updates[5])
    assert isinstance(parsed, PrivateMessageEvent)
    assert [s.type for s in parsed.message] == ["bold", "text", "italic"]
    assert parsed.get_plaintext() == "Bold and italics"
    for update, key in zip(updates[6:9], ("audio", "voice", "document"), strict=True):
        parsed = Event.parse_event(update)
        assert isinstance(parsed, PrivateMessageEvent)
        assert parsed.message[0].type == key
        assert parsed.message[0].data["file"] == update["message"][key]["file_id"]
        assert (
            getattr(parsed.telegram_model.message, key).file_id
            == parsed.message[0].data["file"]
        )


def test_nested_entities_and_utf16_offsets():
    entities = [
        {"type": "expandable_blockquote", "offset": 2, "length": 5},
        {
            "type": "date_time",
            "offset": 3,
            "length": 4,
            "unix_time": 123,
            "date_time_format": "r",
        },
    ]
    text = "\U0001f600 noon"
    message = Message.model_validate({"text": text, "entities": entities})
    assert str(message) == text
    assert [seg.type for seg in message] == ["text", "expandable_blockquote"]
    rebuilt = Entity.build_telegram_entities(message)
    assert [item.model_dump(exclude_none=True) for item in rebuilt] == entities
    message[0].data["text"] = "A"
    assert [item.offset for item in Entity.build_telegram_entities(message)] == [1, 2]


def test_live_photo_preserves_original_and_caption():
    payload = {
        **MESSAGE,
        "caption": "Today",
        "caption_entities": [{"type": "bold", "offset": 0, "length": 5}],
        "has_media_spoiler": True,
        "show_caption_above_media": True,
        "photo": [PHOTO],
        "live_photo": {**VIDEO, "photo": [PHOTO]},
    }
    original = deepcopy(payload)
    parsed = Event.parse_event({"message": payload, "update_id": 1})
    assert [s.type for s in parsed.message] == ["bold", "live_photo"]
    assert isinstance(parsed.message[1], File)
    assert parsed.message[1].data == {
        "file": "clip",
        "photo": "pic",
        "has_spoiler": True,
        "show_caption_above_media": True,
    }
    parsed.message[0].data["text"] = "Tomorrow"
    assert str(parsed.original_message) == "Today"
    assert parsed.telegram_model.message.caption == "Today"
    assert parsed.telegram_model.message.photo[0].file_id == "pic"
    assert payload == original


def test_rich_message_plaintext_and_blocks():
    rich = {
        "blocks": [
            {
                "type": "paragraph",
                "text": ["Hello ", {"type": "bold", "text": "world"}],
            },
            {
                "type": "expandable_blockquote",
                "blocks": [
                    {
                        "type": "paragraph",
                        "text": {
                            "type": "custom_emoji",
                            "custom_emoji_id": "9",
                            "alternative_text": "!",
                        },
                    }
                ],
            },
        ]
    }
    parsed = Event.parse_event(
        {"update_id": 1, "message": {**MESSAGE, "rich_message": rich}}
    )
    assert parsed.get_plaintext() == "Hello world\n!"
    assert parsed.message[0].type == "rich_message"
    assert parsed.message[0].data["rich_message"] == rich
    assert (
        parsed.telegram_model.message.rich_message.blocks[1]
        .blocks[0]
        .text.custom_emoji_id
        == "9"
    )


@pytest.mark.parametrize(
    ("payload", "expected"),
    [
        (
            {
                "document": {"file_id": "old", "file_unique_id": "old"},
                "animation": VIDEO,
            },
            "animation",
        ),
        (
            {
                "location": {"latitude": 1, "longitude": 2},
                "venue": {
                    "location": {"latitude": 1, "longitude": 2},
                    "title": "Cafe",
                    "address": "Street",
                },
            },
            "venue",
        ),
        ({"widget": {"html": "<b>Test</b>"}}, "widget"),
        ({"story": {"chat": MESSAGE["chat"], "id": 5}}, "story"),
        (
            {"paid_media": {"star_count": 2, "paid_media": [{"type": "preview"}]}},
            "paid_media",
        ),
        (
            {"checklist": {"title": "Tasks", "tasks": [{"id": 1, "text": "Test"}]}},
            "checklist",
        ),
        ({"contact": {"first_name": "Alice", "phone_number": "1234"}}, "contact"),
        ({"location": {"latitude": 3.5, "longitude": 5.6}}, "location"),
    ],
)
def test_message_payloads(payload, expected):
    original = deepcopy(payload)
    parsed = Event.parse_event({"update_id": 1, "message": {**MESSAGE, **payload}})
    assert [seg.type for seg in parsed.get_message()] == [expected]
    assert expected in parsed.get_event_description()
    assert payload == original


def test_poll_input_options():
    poll = MessageSegment.poll("Pick", ["A", "B"], type="quiz", correct_option_ids=[1])
    assert [option.text for option in poll.data["options"]] == ["A", "B"]
    assert poll.data["correct_option_ids"] == [1]
