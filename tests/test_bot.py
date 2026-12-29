import json
from pathlib import Path

import pytest
from nonebug import App

from nonebot.adapters.telegram import Event, Adapter
from nonebot.adapters.telegram.event import GroupMessageEvent
from nonebot.adapters.telegram.config import BotConfig

bot_config = BotConfig(token="1234567890:ABCDEFGHIJKLMNOPQRSTUVWXYZABCDEFGHI")


async def test_api_result_after_nonebot_hooks(
    app: App, monkeypatch: pytest.MonkeyPatch
):
    from nonebot.exception import MockApiException
    from nonebot.adapters.telegram.bot import Bot
    from nonebot.adapters.telegram.model import BotName

    async def rename(bot, exception, api, data, result):
        if api == "get_my_name" and result == {"name": "original"}:
            raise MockApiException({"name": "replaced"})

    monkeypatch.setattr(Bot, "_called_api_hook", {rename})
    async with app.test_api() as ctx:
        bot = Bot(ctx.create_adapter(base=Adapter), "123", config=bot_config)
        ctx.should_call_api(
            "get_my_name", {"language_code": "zh"}, {"name": "original"}
        )
        assert await bot.get_my_name(language_code="zh") == BotName(name="replaced")

        ctx.should_call_api("get_my_name", {}, {"name": "direct"})
        assert await bot.call_api("get_my_name") == BotName(name="direct")

        ctx.should_call_api("future_method", {}, {"name": "raw"})
        assert await bot.call_api("future_method") == {"name": "raw"}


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
    adapter.adapter_config.proxy = "http://proxy.example.org:8080"
    adapter.request = request  # type: ignore[method-assign]
    bot = Bot(
        adapter,
        Bot.get_bot_id_by_token(config.token),
        config=config,
    )

    await bot.get_updates(timeout=30)

    assert captured_request is not None
    assert str(captured_request.url) == expected_url
    assert captured_request.proxy == "http://proxy.example.org:8080"
    assert captured_request.json == {"timeout": "30"}
    timeout = captured_request.timeout
    assert isinstance(timeout, Timeout)
    assert timeout.read == 35.0
    assert timeout.connect == DEFAULT_TIMEOUT.connect
    assert timeout.total == DEFAULT_TIMEOUT.total


async def test_api_error_mapping(app: App, monkeypatch: pytest.MonkeyPatch):
    import nonebot
    from nonebot.drivers import Response
    from nonebot.adapters.telegram.bot import Bot
    from nonebot.adapters.telegram.exception import (
        ActionFailed,
        NetworkError,
        ApiNotAvailable,
    )

    adapter = Adapter(nonebot.get_driver())
    bot = Bot(adapter, "123", config=bot_config)
    responses = iter(
        [
            Response(403, content=b'{"ok":false,"description":"Forbidden"}'),
            Response(404, content=b'{"ok":false,"description":"Not Found"}'),
            Response(502, content=b"Bad Gateway"),
        ]
    )

    async def request(setup):
        return next(responses)

    monkeypatch.setattr(adapter, "request", request)
    with pytest.raises(ActionFailed) as error:
        await bot.get_me()
    assert error.value.description == "Forbidden"
    with pytest.raises(ApiNotAvailable):
        await bot.get_me()
    with pytest.raises(NetworkError, match="502"):
        await bot.get_me()


@pytest.mark.asyncio
@pytest.mark.parametrize(
    ("text", "entity", "reply", "expected", "to_me"),
    [
        ("@test", "mention", False, "", True),
        ("/auth", "bot_command", False, "/auth", False),
        ("/auth@test  abc", "bot_command", False, "/auth  abc", True),
        ("/auth@TeSt", "bot_command", False, "/auth", True),
        ("/auth@Alias", "bot_command", False, "/auth", True),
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
        bot.active_usernames = {"alias"}
        await bot.handle_event(event)
        assert event.is_tome() is to_me
        assert str(event.get_message()) == expected
        assert str(event.original_message) == text
        if entity == "bot_command":
            assert event.get_message()[0].type == "bot_command"


async def test_update_delivery(app: App, monkeypatch: pytest.MonkeyPatch):
    import asyncio

    import nonebot
    from nonebot.drivers import Request
    from nonebot.adapters.telegram.bot import Bot
    from nonebot.adapters.telegram.model import Update, BotFullInfo

    adapter = Adapter(nonebot.get_driver())
    bot = Bot(adapter, "123", config=bot_config)
    raw = {
        "update_id": 17,
        "message": {
            "message_id": 1,
            "date": 1,
            "chat": {"type": "private", "id": 42},
            "text": "hello",
        },
    }
    update = Update.model_validate(raw)
    offsets = []
    events = []

    async def call_api(api, **params):
        if api == "get_me":
            return BotFullInfo.model_construct(username="test")
        if api == "get_updates":
            offsets.append(params["offset"])
            if len(offsets) == 1:
                return [update]
            raise asyncio.CancelledError
        return True

    async def receive(event):
        events.append(event)

    monkeypatch.setattr(bot, "call_api", call_api)
    monkeypatch.setattr(bot, "handle_event", receive)
    try:
        with pytest.raises(asyncio.CancelledError):
            await adapter.poll(bot)
        await asyncio.gather(*adapter.tasks)
        assert offsets == [None, 18]
        assert events[0].telegram_model is update

        request = Request(
            "POST",
            "https://example.org/telegram",
            headers={"X-Telegram-Bot-Api-Secret-Token": bot.secret_token},
            content=json.dumps(raw).encode(),
        )
        assert (await adapter.handle_http(request)).status_code == 204
        await asyncio.gather(*adapter.tasks)
        polled, webhook = events
        assert webhook.get_plaintext() == polled.get_plaintext() == "hello"
        assert webhook.get_target() == polled.get_target()
        assert webhook.telegram_model == update
    finally:
        adapter.bot_disconnect(bot)


async def test_guest_message_uses_query_instead_of_chat(app: App):
    import nonebot
    from nonebot.drivers import Response
    from nonebot.adapters.telegram.bot import Bot
    from nonebot.adapters.telegram.model import SentGuestMessage
    from nonebot.adapters.telegram.message import Bold

    event = Event.parse_event(
        {
            "update_id": 1,
            "guest_message": {
                "message_id": 2,
                "date": 1,
                "chat": {"type": "group", "id": -10},
                "guest_query_id": "query",
                "text": "hello",
            },
        }
    )
    requests = []

    async def request(setup):
        requests.append(setup)
        return Response(
            200,
            content=b'{"ok":true,"result":{"inline_message_id":"reply"}}',
            request=setup,
        )

    adapter = Adapter(nonebot.get_driver())
    adapter.request = request  # type: ignore[method-assign]
    bot = Bot(adapter, "123", config=bot_config)
    sent = await bot.send(event, Bold("Hi"))
    assert isinstance(sent, SentGuestMessage)
    assert sent.inline_message_id == "reply"
    (reply,) = requests
    assert reply.url.path.endswith("/answerGuestQuery")
    assert reply.json["guest_query_id"] == "query"
    assert "chat_id" not in reply.json
    assert json.loads(reply.json["result"])["input_message_content"] == {
        "message_text": "Hi",
        "entities": [{"type": "bold", "offset": 0, "length": 2}],
    }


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
    from nonebot.adapters.telegram.message import Animation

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
    await bot.send_to(1, Animation(header))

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


async def test_live_photo_in_direct_topic(app: App):
    import nonebot
    from nonebot.drivers import Response
    from nonebot.adapters.telegram.bot import Bot
    from nonebot.adapters.telegram.message import Bold, LivePhoto

    message = {
        "message_id": 1,
        "date": 1,
        "chat": {"id": -8, "type": "supergroup", "is_direct_messages": True},
        "direct_messages_topic": {"topic_id": 9},
        "text": "hello",
    }
    requests = []

    async def request(setup):
        requests.append(setup)
        return Response(
            200,
            content=json.dumps({"ok": True, "result": message}).encode(),
            request=setup,
        )

    adapter = Adapter(nonebot.get_driver())
    adapter.request = request  # type: ignore[method-assign]
    bot = Bot(adapter, "123", config=bot_config)
    event = Event.parse_event({"update_id": 1, "message": message})
    photo = LivePhoto(("clip.mp4", b"video"), ("still.jpg", b"photo"))
    await bot.send(event, photo + Bold("Live"))
    (sent,) = requests
    assert sent.url.path.endswith("/sendLivePhoto")
    assert sent.data["direct_messages_topic_id"] == "9"
    assert sent.data["caption"] == "Live"
    assert json.loads(sent.data["caption_entities"]) == [
        {"type": "bold", "offset": 0, "length": 4}
    ]
    assert dict(sent.files) == {
        "live_photo": ("clip.mp4", b"video", None),
        "photo": ("still.jpg", b"photo", None),
    }


@pytest.mark.asyncio
async def test_send_to(app: App):
    from nonebot.adapters.telegram.bot import Bot
    from nonebot.adapters.telegram.model import Chat, InputMediaAudio, InputMediaPhoto
    from nonebot.adapters.telegram.model import Message as ReturnMessage
    from nonebot.adapters.telegram.message import Audio, Photo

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
                "media": [
                    InputMediaPhoto(
                        media="test.jpg",
                        has_spoiler=True,
                    ),
                    InputMediaAudio(
                        media="test.ogg",
                    ),
                ],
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
        message = Photo("test.jpg", has_spoiler=True) + Audio("test.ogg")
        await bot.send_to(
            chat_id=1234567890,
            message=message,
        )
        assert isinstance(message[0], Photo)
        assert message[0].file == "test.jpg"
        assert isinstance(message[1], Audio)
        assert message[1].file == "test.ogg"
