from copy import deepcopy
import json
from pathlib import Path

import pytest

from nonebot.adapters.telegram import Event, event, model
from nonebot.adapters.telegram.event import (
    ChatTarget,
    GuestTarget,
    ChatNoticeEvent,
    BaseMessageEvent,
)

USER = {"id": 42, "is_bot": False, "first_name": "Alice"}
CHAT = {"id": 42, "type": "private"}
GROUP = {"id": -7, "type": "supergroup"}
MESSAGE = {"message_id": 10, "from": USER, "date": 1, "chat": CHAT}
QUERY = {"id": "q", "from": USER, "data": "go", "chat_instance": "chat"}
SOURCE = {"source": "premium", "user": USER}
MEMBERSHIP = {
    "chat": GROUP,
    "date": 1,
    "from": USER,
    "old_chat_member": {"status": "left", "user": USER},
    "new_chat_member": {"status": "member", "user": USER},
}


def test_all_update_fields_have_event_routes():
    assert set(Event._update_events) == model.Update.model_fields.keys() - {"update_id"}


def test_from_update_preserves_the_validated_payload():
    update = model.Update.model_validate(
        {"update_id": 1, "message": {**MESSAGE, "text": "before"}}
    )
    parsed = Event.from_update(update)
    assert isinstance(parsed, event.PrivateMessageEvent)
    assert parsed.telegram_model is update
    assert parsed.get_user() is update.message.from_
    assert parsed.get_user_id() == "42"
    assert parsed.get_target() == ChatTarget(42)
    parsed.message.clear()
    assert parsed.original_message.extract_plain_text() == "before"
    assert update.message.text == "before"


def test_legacy_updates():
    updates = json.loads(Path(__file__).with_name("updates.json").read_text("utf8"))
    for index, expected in [
        (0, event.PrivateMessageEvent),
        (1, event.PrivateMessageEvent),
        (2, event.PrivateMessageEvent),
        (3, event.PrivateMessageEvent),
        (4, event.PrivateEditedMessageEvent),
        (9, event.InlineQueryEvent),
        (10, event.ChosenInlineResultEvent),
        (11, event.CallbackQueryEvent),
    ]:
        original = deepcopy(updates[index])
        parsed = Event.parse_event(updates[index])
        assert isinstance(parsed, expected)
        assert updates[index] == original
    forwarded = Event.parse_event(updates[1])
    assert forwarded.model_extra == {
        "forward_from": updates[1]["message"]["forward_from"],
        "forward_date": updates[1]["message"]["forward_date"],
    }
    reply = Event.parse_event(updates[3]).telegram_model.message
    assert (
        reply.reply_to_message.text == updates[3]["message"]["reply_to_message"]["text"]
    )


@pytest.mark.parametrize(
    ("key", "payload", "name", "session"),
    [
        (
            "business_connection",
            {
                "id": "ac",
                "user": USER,
                "user_chat_id": 42,
                "date": 1,
                "is_enabled": True,
            },
            "notice.business_connection",
            "notice_42",
        ),
        (
            "deleted_business_messages",
            {"business_connection_id": "ac", "chat": CHAT, "message_ids": [5]},
            "notice.deleted_business_messages",
            "business_ac_private_42",
        ),
        (
            "message_reaction",
            {
                "chat": GROUP,
                "message_id": 7,
                "date": 1,
                "user": USER,
                "old_reaction": [],
                "new_reaction": [{"type": "paid"}],
            },
            "notice.message_reaction",
            "group_-7_42",
        ),
        (
            "message_reaction_count",
            {
                "chat": GROUP,
                "message_id": 7,
                "date": 1,
                "reactions": [{"type": {"type": "paid"}, "total_count": 2}],
            },
            "notice.message_reaction_count",
            "group_-7",
        ),
        (
            "shipping_query",
            {
                "from": USER,
                "id": "q",
                "invoice_payload": "abc",
                "shipping_address": {
                    "country_code": "US",
                    "state": "CA",
                    "city": "Berkeley",
                    "street_line1": "1 Main St",
                    "street_line2": "",
                    "post_code": "94704",
                },
            },
            "request.shipping_query",
            "request_42",
        ),
        (
            "pre_checkout_query",
            {
                "from": USER,
                "id": "q",
                "invoice_payload": "abc",
                "currency": "XTR",
                "total_amount": 1,
            },
            "request.pre_checkout_query",
            "request_42",
        ),
        (
            "purchased_paid_media",
            {"from": USER, "paid_media_payload": "abc"},
            "notice.purchased_paid_media",
            "notice_42",
        ),
        (
            "poll",
            {
                "id": "p",
                "question": "Choose",
                "options": [{"persistent_id": "a", "text": "A", "voter_count": 1}],
                "total_voter_count": 1,
                "is_closed": False,
                "is_anonymous": True,
                "type": "regular",
                "allows_multiple_answers": False,
                "allows_revoting": True,
                "members_only": False,
            },
            "notice.poll",
            "poll_p",
        ),
        (
            "poll_answer",
            {
                "poll_id": "p",
                "voter_chat": GROUP,
                "option_ids": [0],
                "option_persistent_ids": ["a"],
            },
            "notice.poll_answer",
            "poll_p_chat-7",
        ),
        (
            "poll_answer",
            {
                "poll_id": "p",
                "user": USER,
                "option_ids": [0],
                "option_persistent_ids": ["a"],
            },
            "notice.poll_answer",
            "poll_p_42",
        ),
        ("my_chat_member", MEMBERSHIP, "notice.my_chat_member.updated", "group_-7_42"),
        ("chat_member", MEMBERSHIP, "notice.chat_member.updated", "group_-7_42"),
        (
            "chat_join_request",
            {"chat": GROUP, "from": USER, "date": 1, "user_chat_id": 42},
            "request.chat_join",
            "group_-7_42",
        ),
        (
            "chat_boost",
            {
                "chat": GROUP,
                "boost": {
                    "boost_id": "b",
                    "add_date": 1,
                    "expiration_date": 2,
                    "source": SOURCE,
                },
            },
            "notice.chat_boost",
            "group_-7_42",
        ),
        (
            "removed_chat_boost",
            {"chat": GROUP, "boost_id": "b", "remove_date": 2, "source": SOURCE},
            "notice.removed_chat_boost",
            "group_-7_42",
        ),
        (
            "managed_bot",
            {"user": USER, "bot": {**USER, "id": 7, "is_bot": True}},
            "notice.managed_bot",
            "notice_42",
        ),
        (
            "subscription",
            {"user": USER, "invoice_payload": "abc", "state": "active"},
            "notice.subscription",
            "notice_42",
        ),
        (
            "stopped_message_generation",
            {"chat": CHAT, "message_thread_id": 8, "draft_id": 99},
            "notice.stopped_message_generation",
            "private_42_thread8",
        ),
    ],
)
def test_update_routes(key, payload, name, session):
    parsed = Event.parse_event({key: payload, "update_id": 3})
    assert parsed.get_type() == name.partition(".")[0]
    assert parsed.get_event_name() == name
    assert parsed.get_session_id() == session
    assert (
        getattr(parsed.telegram_model, key).model_dump(
            by_alias=True, exclude_unset=True
        )
        == payload
    )


def test_reaction_on_behalf_of_channel():
    parsed = Event.from_update(
        {
            "update_id": 1,
            "message_reaction": {
                "chat": GROUP,
                "message_id": 7,
                "date": 1,
                "actor_chat": {"id": -8, "type": "channel"},
                "old_reaction": [],
                "new_reaction": [{"type": "paid"}],
            },
        }
    )
    assert isinstance(parsed, ChatNoticeEvent)
    assert parsed.get_target() == ChatTarget(-7)
    assert parsed.get_user() is None
    with pytest.raises(ValueError, match="no user"):
        parsed.get_user_id()
    assert parsed.get_session_id() == "group_-7_chat-8"


@pytest.mark.parametrize(
    ("key", "extra", "session"),
    [
        ("callback_query", {"inline_message_id": "inline"}, "inline_chat_42"),
        (
            "widget_query",
            {"chat": GROUP, "message_id": 8, "type": {"type": "data"}},
            "group_-7_42",
        ),
        (
            "shared_widget_query",
            {"widget_id": "id", "type": {"type": "data"}},
            "inline_42",
        ),
    ],
)
def test_inline_queries(key, extra, session):
    payload = {**QUERY, **extra}
    if key == "shared_widget_query":
        del payload["chat_instance"]
    parsed = Event.parse_event({"update_id": 1, key: payload})
    assert parsed.get_event_name() == f"inline.{key}"
    assert parsed.get_user_id() == "42"
    assert parsed.get_session_id() == session
    assert parsed.get_plaintext() == "go"
    assert parsed.get_target() == (ChatTarget(-7) if "chat" in extra else None)


def test_inaccessible_callback_uses_chat_and_clicking_user():
    parsed = Event.parse_event(
        {
            "update_id": 1,
            "callback_query": {
                **QUERY,
                "message": {"chat": GROUP, "date": 0, "message_id": 7},
            },
        }
    )
    assert parsed.get_target() == ChatTarget(-7)
    assert parsed.get_session_id() == "group_-7_42"


@pytest.mark.parametrize(
    ("context", "scene", "session", "target"),
    [
        (
            {"is_topic_message": True, "message_thread_id": 9},
            event.PrivateChatEvent,
            "private_42_thread9",
            ChatTarget(42, message_thread_id=9),
        ),
        (
            {"chat": GROUP, "is_topic_message": True, "message_thread_id": 9},
            event.ForumTopicEvent,
            "group_-7_thread9_42",
            ChatTarget(-7, message_thread_id=9),
        ),
        (
            {"chat": GROUP, "message_thread_id": 9},
            event.GroupChatEvent,
            "group_-7_42",
            ChatTarget(-7),
        ),
        (
            {"business_connection_id": "ac", "message_thread_id": 9},
            event.PrivateChatEvent,
            "business_ac_private_42_thread9",
            ChatTarget(42, message_thread_id=9, business_connection_id="ac"),
        ),
        (
            {
                "chat": {**GROUP, "is_direct_messages": True},
                "direct_messages_topic": {"topic_id": 3, "user": USER},
            },
            event.GroupChatEvent,
            "group_-7_direct3_42",
            ChatTarget(-7, direct_messages_topic_id=3),
        ),
    ],
)
def test_topic_session(context, scene, session, target):
    payload = {**MESSAGE, **context, "text": "Hi"}
    received = Event.parse_event({"update_id": 1, "message": payload})
    edited = Event.parse_event(
        {"update_id": 2, "edited_message": {**payload, "edit_date": 2}}
    )
    button_message = {**payload, "from": {**USER, "id": 99, "is_bot": True}}
    callback = Event.parse_event(
        {"update_id": 3, "callback_query": {**QUERY, "message": button_message}}
    )
    assert isinstance(received, BaseMessageEvent)
    assert isinstance(edited, BaseMessageEvent)
    assert isinstance(received, event.MessageEvent)
    assert isinstance(edited, event.EditedMessageEvent)
    assert not isinstance(edited, event.MessageEvent)
    assert isinstance(received, scene)
    assert isinstance(edited, scene)
    if scene is event.ForumTopicEvent:
        assert isinstance(received, event.GroupMessageEvent)
        assert isinstance(edited, event.GroupEditedMessageEvent)
        assert isinstance(edited, event.GroupChatEvent)
    else:
        assert not isinstance(received, event.ForumTopicEvent)
        assert not isinstance(edited, event.ForumTopicEvent)
    for parsed in (received, edited, callback):
        assert parsed.get_user().id == 42
        assert parsed.get_session_id() == session
        assert parsed.get_target() == target
        assert parsed.message_thread_id == context.get("message_thread_id")
    assert received.direct_messages_topic == callback.direct_messages_topic


@pytest.mark.parametrize(
    ("key", "extra", "expected", "session"),
    [
        (
            "business_message",
            {"business_connection_id": "ac"},
            event.BusinessMessageEvent,
            "business_ac_private_42",
        ),
        (
            "edited_business_message",
            {"business_connection_id": "ac", "edit_date": 2},
            event.EditedBusinessMessageEvent,
            "business_ac_private_42",
        ),
        (
            "guest_message",
            {"guest_query_id": "q", "chat": GROUP},
            event.GuestMessageEvent,
            "guest_group_-7_42",
        ),
        (
            "channel_post",
            {"chat": {"id": -1, "type": "channel"}},
            event.ChannelPostEvent,
            "channel_-1",
        ),
        (
            "edited_channel_post",
            {"chat": {"id": -1, "type": "channel"}, "edit_date": 2},
            event.EditedChannelPostEvent,
            "channel_-1",
        ),
    ],
)
def test_message_context(key, extra, expected, session):
    payload = {**MESSAGE, **extra, "text": "hello"}
    if payload["chat"]["type"] == "channel":
        del payload["from"]
    parsed = Event.parse_event({key: payload, "update_id": 1})
    assert isinstance(parsed, expected)
    assert parsed.get_plaintext() == "hello"
    assert parsed.get_session_id() == session
    if payload["chat"]["type"] == "channel":
        assert isinstance(parsed, event.ChannelEvent)
    if key == "guest_message":
        assert parsed.get_target() == GuestTarget("q")


@pytest.mark.parametrize(
    ("field", "value", "name"),
    [
        ("forum_topic_closed", {}, "notice.forum_topic.closed"),
        (
            "checklist_tasks_done",
            {"marked_as_done_task_ids": [1]},
            "notice.checklist_tasks_done",
        ),
        ("write_access_allowed", {"inviter": USER}, "notice.write_access_allowed"),
        ("chat_owner_changed", {"new_owner": USER}, "notice.chat_owner_changed"),
        (
            "web_app_data",
            {"data": "data", "button_text": "open"},
            "notice.web_app_data",
        ),
    ],
)
def test_service_message(field, value, name):
    parsed = Event.parse_event({"update_id": 1, "message": {**MESSAGE, field: value}})
    assert isinstance(parsed, event.ServiceMessageEvent)
    assert isinstance(parsed, event.NoticeEvent)
    assert not isinstance(parsed, BaseMessageEvent)
    assert parsed.get_target() == ChatTarget(42)
    assert parsed.get_event_name() == name
    assert parsed.get_user_id() == "42"
    assert getattr(parsed, field).model_dump(exclude_none=True) == value


def test_inaccessible_pinned_message():
    pinned = {"chat": GROUP, "date": 0, "message_id": 7}
    parsed = Event.parse_event(
        {
            "update_id": 2,
            "message": {
                **MESSAGE,
                "chat": GROUP,
                "is_topic_message": True,
                "message_thread_id": 9,
                "pinned_message": pinned,
            },
        }
    )
    assert isinstance(parsed, event.PinnedMessageEvent)
    assert parsed.get_target() == ChatTarget(-7, message_thread_id=9)
    assert parsed.get_session_id() == "group_-7_thread9_42"
    assert parsed.pinned_message.message_id == 7
    with pytest.raises(ValueError, match="no message"):
        parsed.get_message()
