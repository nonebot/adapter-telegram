import json
from pathlib import Path

import pytest
from nonebug import App

from nonebot.adapters.telegram import Event, Adapter
from nonebot.adapters.telegram.event import GroupMessageEvent
from nonebot.adapters.telegram.config import BotConfig

bot_config = BotConfig(token="1234567890:ABCDEFGHIJKLMNOPQRSTUVWXYZABCDEFGHI")


@pytest.mark.asyncio
@pytest.mark.parametrize(
    ("config", "expected_url"),
    [
        (bot_config, f"https://api.telegram.org/bot{bot_config.token}/getUpdates"),
        (
            BotConfig(token=bot_config.token, is_test=True),
            f"https://api.telegram.org/bot{bot_config.token}/test/getUpdates",
        ),
    ],
)
async def test_get_updates_request(app: App, config: BotConfig, expected_url: str):
    import nonebot
    from nonebot.drivers import DEFAULT_TIMEOUT, Timeout, Response
    from nonebot.adapters.telegram.bot import Bot

    captured_request = None

    async def request(setup):
        nonlocal captured_request
        captured_request = setup
        return Response(
            200,
            content=b'{"ok": true, "result": []}',
            request=setup,
        )

    adapter = Adapter(nonebot.get_driver())
    adapter.request = request  # type: ignore[method-assign]
    bot = Bot(
        adapter,
        Bot.get_bot_id_by_token(config.token),
        config=config,
    )

    await bot.get_updates(timeout=30)

    assert captured_request is not None
    assert str(captured_request.url) == expected_url
    timeout = captured_request.timeout
    assert isinstance(timeout, Timeout)
    assert timeout.read == 35.0
    assert timeout.connect == DEFAULT_TIMEOUT.connect
    assert timeout.total == DEFAULT_TIMEOUT.total


@pytest.mark.asyncio
@pytest.mark.parametrize(
    ("text", "entity", "reply", "expected", "to_me"),
    [
        ("@test", "mention", False, "", True),
        ("/auth", "bot_command", False, "/auth", False),
        ("/auth@test  abc", "bot_command", False, "/auth  abc", True),
        ("/auth@TeSt", "bot_command", False, "/auth", True),
        ("/auth@other", "bot_command", False, "/auth@other", False),
        ("/auth@test", "bot_command", True, "/auth", True),
        ("/auth@other", "bot_command", True, "/auth@other", True),
        ("/auth@test", None, False, "/auth@test", False),
    ],
)
async def test_check_tome(app: App, text, entity, reply, expected, to_me):
    from nonebot.adapters.telegram.bot import Bot

    with (Path(__file__).parent / "updates.json").open("r", encoding="utf8") as f:
        test_updates = json.load(f)
    test_update = test_updates[0]
    message = test_update["message"]
    message["chat"]["type"] = "group"
    if reply:
        message["reply_to_message"] = {
            **message,
            "from": {"id": 1234567890, "is_bot": True, "first_name": "Test"},
        }
    message["text"] = text
    if entity:
        message["entities"] = [
            {"type": entity, "offset": 0, "length": len(text.split()[0])}
        ]
    event = Event.parse_event(test_update)
    assert isinstance(event, GroupMessageEvent)

    async with app.test_api() as ctx:
        bot = Bot(
            ctx.create_adapter(base=Adapter),
            Bot.get_bot_id_by_token(bot_config.token),
            config=bot_config,
        )
        bot.username = "test"
        await bot.handle_event(event)
        assert event.is_tome() is to_me
        assert str(event.get_message()) == expected
        assert str(event.original_message) == text
        if entity == "bot_command":
            assert event.get_message()[0].type == "bot_command"


@pytest.mark.asyncio
async def test_callback_got_in_forum_topic(app: App):
    import nonebot
    from nonebot import on
    from nonebot.params import ArgPlainText
    from nonebot.drivers import Response
    from nonebot.adapters.telegram.bot import Bot
    from nonebot.adapters.telegram.event import MessageEvent, CallbackQueryEvent

    chat = {"id": -100, "type": "supergroup"}
    user = {"id": 42, "is_bot": False, "first_name": "Alice"}
    topic = {"chat": chat, "date": 1, "is_topic_message": True, "message_thread_id": 7}
    callback = CallbackQueryEvent.model_validate(
        {
            "id": "q",
            "chat_instance": "instance",
            "from": user,
            "data": "name",
            "message": {**topic, "message_id": 8},
        }
    )
    prompts = []
    answers = []

    async def request(setup):
        prompts.append(setup.json)
        return Response(
            200,
            content=json.dumps(
                {"ok": True, "result": {**topic, "message_id": 9}}
            ).encode(),
            request=setup,
        )

    adapter = Adapter(nonebot.get_driver())
    adapter.request = request  # type: ignore[method-assign]
    bot = Bot(adapter, "123", config=bot_config)
    matcher = on("inline")

    @matcher.got("name", prompt="Name?")
    async def receive(name: str = ArgPlainText("name")):
        answers.append(name)

    async with app.test_matcher(matcher) as ctx:
        ctx.receive_event(bot, callback)
        ctx.should_rejected(matcher)
        for uid, thread, text in [
            (43, 7, "other user"),
            (42, 8, "other topic"),
            (42, 7, "Alice"),
        ]:
            reply = MessageEvent.parse_event(
                {
                    **topic,
                    "message_id": 10,
                    "from": {**user, "id": uid},
                    "message_thread_id": thread,
                    "text": text,
                }
            )
            ctx.receive_event(bot, reply)

    assert prompts == [{"chat_id": "-100", "message_thread_id": "7", "text": "Name?"}]
    assert answers == ["Alice"]


@pytest.mark.asyncio
@pytest.mark.parametrize("header", [b"GIF87a", b"GIF89a"])
async def test_gif_animation_upload(app: App, header: bytes):
    import httpx

    import nonebot
    from nonebot.drivers import Response
    from nonebot.adapters.telegram.bot import Bot
    from nonebot.adapters.telegram.message import File

    captured_request = None

    async def request(setup):
        nonlocal captured_request
        captured_request = setup
        return Response(
            200,
            content=(
                b'{"ok":true,"result":{"message_id":1,"date":1,'
                b'"chat":{"id":1,"type":"private"}}}'
            ),
            request=setup,
        )

    adapter = Adapter(nonebot.get_driver())
    adapter.request = request  # type: ignore[method-assign]
    bot = Bot(adapter, "123", config=bot_config)
    await bot.send_to(1, File.animation(header))

    assert captured_request is not None
    assert captured_request.url.path.endswith("/sendAnimation")
    body = httpx.Request(
        "POST",
        str(captured_request.url),
        data=captured_request.data,
        files=captured_request.files,
    ).read()
    assert b"content-type: image/gif" in body.lower()
    assert header in body


@pytest.mark.asyncio
async def test_send_to(app: App):
    from nonebot.adapters.telegram.bot import Bot
    from nonebot.adapters.telegram.model import Chat, InputMediaAudio, InputMediaPhoto
    from nonebot.adapters.telegram.model import Message as ReturnMessage
    from nonebot.adapters.telegram.message import File, Message

    with (Path(__file__).parent / "updates.json").open("r", encoding="utf8") as f:
        test_updates = json.load(f)
    test_update = test_updates[0]
    test_update["message"]["chat"]["type"] = "group"
    test_update["message"]["text"] = "@test"
    test_update["message"]["entities"] = [{"type": "mention", "offset": 0, "length": 5}]
    event = Event.parse_event(test_update)
    assert isinstance(event, GroupMessageEvent)

    async with app.test_api() as ctx:
        bot = Bot(
            ctx.create_adapter(base=Adapter),
            Bot.get_bot_id_by_token(bot_config.token),
            config=bot_config,
        )
        bot.username = "test"
        ctx.should_call_api(
            "send_media_group",
            {
                "chat_id": 1234567890,
                "message_thread_id": None,
                "media": [
                    InputMediaPhoto(
                        media="test.jpg",
                        has_spoiler=True,
                    ),
                    InputMediaAudio(
                        media="test.ogg",
                    ),
                ],
                "reply_parameters": None,
                "disable_notification": None,
                "protect_content": None,
                "reply_to_message_id": None,
                "allow_sending_without_reply": None,
                "business_connection_id": None,
                "allow_paid_broadcast": None,
                "message_effect_id": None,
            },
            [
                ReturnMessage(
                    message_id=1, date=111, chat=Chat(id=1, type="group")
                ).model_dump(),
                ReturnMessage(
                    message_id=2, date=222, chat=Chat(id=2, type="group")
                ).model_dump(),
            ],
        )
        message = Message(
            [File.photo("test.jpg", has_spoiler=True), File.audio("test.ogg")]
        )
        await bot.send_to(
            chat_id=1234567890,
            message=message,
        )
        assert message[0].data.get("file") == "test.jpg"
        assert message[1].data.get("file") == "test.ogg"
