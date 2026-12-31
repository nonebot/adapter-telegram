import json
from pathlib import Path

import pytest
from nonebug import App

from nonebot.adapters.telegram import Event, Adapter, exception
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
        if api == "getMyName" and result == {"name": "original"}:
            raise MockApiException({"name": "replaced"})

    monkeypatch.setattr(Bot, "_called_api_hook", {rename})
    async with app.test_api() as ctx:
        bot = Bot(ctx.create_adapter(base=Adapter), "123", config=bot_config)
        ctx.should_call_api("getMyName", {"language_code": "zh"}, {"name": "original"})
        assert await bot.get_my_name(language_code="zh") == BotName(name="replaced")

        ctx.should_call_api("getMyName", {}, {"name": "original"})
        assert await bot.call_api("getMyName") == {"name": "replaced"}

        ctx.should_call_api(
            "setWebhook",
            {"url": "https://example.org", "drop_pending_updates": False},
            True,
        )
        assert await bot.set_webhook(
            url="https://example.org", ip_address=None, drop_pending_updates=False
        )

        ctx.should_call_api("futureMethod", {}, {"name": "raw"})
        assert await bot.call_api("futureMethod") == {"name": "raw"}


async def test_generated_union_results(app: App):
    from nonebot.adapters.telegram.bot import Bot
    from nonebot.adapters.telegram.model import Message, ChatMemberLeft

    async with app.test_api() as ctx:
        bot = Bot(ctx.create_adapter(base=Adapter), "123", config=bot_config)
        member = {
            "status": "left",
            "user": {"id": 42, "is_bot": False, "first_name": "Alice"},
        }
        ctx.should_call_api("getChatMember", {"chat_id": -7, "user_id": 42}, member)
        assert isinstance(
            await bot.get_chat_member(chat_id=-7, user_id=42), ChatMemberLeft
        )

        params = {"chat_id": -7, "message_id": 1, "text": "updated"}
        ctx.should_call_api(
            "editMessageText",
            params,
            {"chat": {"id": -7, "type": "group"}, "message_id": 1, "date": 2},
        )
        assert isinstance(await bot.edit_message_text(**params), Message)

        inline = {"inline_message_id": "id", "text": "updated"}
        ctx.should_call_api("editMessageText", inline, True)
        assert await bot.edit_message_text(**inline) is True


async def test_generated_method_signature_and_raw_endpoint(
    monkeypatch: pytest.MonkeyPatch,
):
    from typing import Unpack, get_type_hints

    import nonebot
    from nonebot.drivers import Response
    from nonebot.adapters.telegram.bot import Bot
    from nonebot.adapters.telegram.params import GetFileParams, SendMessageParams

    adapter = Adapter(nonebot.get_driver())
    bot = Bot(adapter, "123", config=bot_config)
    endpoints = []

    async def request(setup):
        endpoints.append(setup.url.name)
        return Response(
            200, content=b'{"ok":true,"result":{"file_id":"x","file_unique_id":"y"}}'
        )

    monkeypatch.setattr(adapter, "request", request)
    assert get_type_hints(bot.get_file)["kwargs"] == Unpack[GetFileParams]
    assert GetFileParams.__required_keys__ == {"file_id"}
    assert get_type_hints(bot.send_message)["kwargs"] == Unpack[SendMessageParams]
    assert SendMessageParams.__required_keys__ == {"text"}
    assert "chat_id" in SendMessageParams.__optional_keys__
    assert (await bot.get_file(file_id="x")).file_unique_id == "y"
    raw = {"file_id": "x", "file_unique_id": "y"}
    assert await bot.call_api("getFile", file_id="x") == raw
    assert await bot.call_api("custom_endpoint") == raw
    assert endpoints == ["getFile", "getFile", "custom_endpoint"]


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
    from nonebot.adapters.telegram.model import Update

    captured_request = None

    async def request(setup):
        nonlocal captured_request
        captured_request = setup
        return Response(
            200,
            content=b'{"ok": true, "result": [{"update_id": 7}]}',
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

    assert await bot.get_updates(timeout=30) == [Update(update_id=7)]

    assert captured_request is not None
    assert str(captured_request.url) == expected_url
    assert captured_request.proxy == "http://proxy.example.org:8080"
    assert captured_request.json == {"timeout": 30}
    timeout = captured_request.timeout
    assert isinstance(timeout, Timeout)
    assert timeout.read == 35.0
    assert timeout.connect == DEFAULT_TIMEOUT.connect
    assert timeout.total == DEFAULT_TIMEOUT.total


@pytest.mark.parametrize(
    ("status", "code", "parameters", "expected"),
    [
        (200, 400, None, exception.BadRequest),
        (401, 401, None, exception.Unauthorized),
        (403, None, None, exception.Forbidden),
        (409, 409, None, exception.Conflict),
        (429, 429, None, exception.TooManyRequests),
        (429, 429, {"retry_after": 17}, exception.RetryAfter),
        (400, 400, {"migrate_to_chat_id": -1001234567890}, exception.ChatMigrated),
        (500, 500, None, exception.ServerError),
        (200, 418, None, exception.ActionFailed),
    ],
)
async def test_api_error_mapping(
    monkeypatch: pytest.MonkeyPatch, status, code, parameters, expected
):
    import nonebot
    from nonebot.drivers import Response
    from nonebot.exception import ActionFailed as BaseActionFailed
    from nonebot.adapters.telegram.bot import Bot
    from nonebot.adapters.telegram.model import ResponseParameters

    adapter = Adapter(nonebot.get_driver())
    bot = Bot(adapter, "123", config=bot_config)
    payload = {"ok": False, "description": "Telegram error"}
    if code is not None:
        payload["error_code"] = code
    if parameters is not None:
        payload["parameters"] = parameters

    async def request(setup):
        return Response(status, content=json.dumps(payload).encode())

    failures = []

    async def on_called(bot, exception, api, data, result):
        failures.append((api, exception, result))

    monkeypatch.setattr(adapter, "request", request)
    monkeypatch.setattr(Bot, "_called_api_hook", {on_called})
    with pytest.raises(exception.ActionFailed) as error:
        await bot.send_message(chat_id=42, text="hello")
    exc = error.value
    assert type(exc) is expected
    assert isinstance(exc, BaseActionFailed)
    assert exc.adapter_name == "Telegram"
    assert exc.error_code == code
    assert exc.description == "Telegram error"
    assert failures == [("sendMessage", exc, None)]
    if parameters is None:
        assert exc.parameters is None
    else:
        assert isinstance(exc.parameters, ResponseParameters)
        assert exc.parameters.model_dump(exclude_none=True) == parameters
    if isinstance(exc, exception.RetryAfter):
        assert isinstance(exc, exception.TooManyRequests)
        assert exc.retry_after == 17
    if isinstance(exc, exception.ChatMigrated):
        assert isinstance(exc, exception.BadRequest)
        assert exc.migrate_to_chat_id == -1001234567890


async def test_unavailable_api_and_network_errors(monkeypatch: pytest.MonkeyPatch):
    import nonebot
    from nonebot.drivers import Response
    from nonebot.adapters.telegram.bot import Bot
    from nonebot.adapters.telegram.exception import NetworkError, ApiNotAvailable

    adapter = Adapter(nonebot.get_driver())
    bot = Bot(adapter, "123", config=bot_config)
    timeout = TimeoutError("connection timed out")

    async def request(setup):
        if setup.url.name == "unknownMethod":
            return Response(
                404, content=b'{"ok":false,"error_code":404,"description":"Not Found"}'
            )
        raise timeout

    monkeypatch.setattr(adapter, "request", request)
    with pytest.raises(ApiNotAvailable) as error:
        await bot.call_api("unknownMethod")
    assert error.value.error_code == 404
    assert error.value.description == "Not Found"
    with pytest.raises(NetworkError) as failure:
        await bot.get_me()
    assert failure.value.status_code is None
    assert failure.value.__cause__ is timeout


@pytest.mark.parametrize(
    ("status", "content"),
    [(502, b"Bad Gateway"), (200, None), (200, b'{"ok":true}')],
)
def test_invalid_api_response(status, content):
    from nonebot.drivers import Response
    from nonebot.adapters.telegram.request import parse_response
    from nonebot.adapters.telegram.exception import NetworkError

    with pytest.raises(NetworkError, match=str(status)) as error:
        parse_response(Response(status, content=content))
    assert error.value.status_code == status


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


@pytest.mark.parametrize("with_polling", [False, True])
async def test_adapter_shutdown(monkeypatch: pytest.MonkeyPatch, with_polling: bool):
    import asyncio

    from httpx import AsyncClient, ASGITransport

    from nonebot.config import Env, Config
    from nonebot.drivers.fastapi import Driver
    from nonebot.adapters.telegram.bot import Bot
    from nonebot.adapters.telegram.model import BotFullInfo

    bots = [{"token": "1:test", "is_webhook": True, "allowed_updates": ["message"]}]
    if with_polling:
        bots.append({"token": "2:test"})
    driver = Driver(
        Env(), Config(telegram_bots=bots, telegram_webhook_url="https://example.org")
    )
    adapter = Adapter(driver)
    polling = asyncio.Event()
    handling = asyncio.Event()
    finished = set()
    webhooks = []

    async def call_api(bot, api, **params):
        if api == "getMe":
            return BotFullInfo.model_construct(username=f"bot{bot.self_id}")
        if api == "setWebhook":
            webhooks.append(params)
        if api == "getUpdates":
            polling.set()
            try:
                await asyncio.Event().wait()
            finally:
                finished.add("poll")
        return True

    async def handle_event(bot, event):
        handling.set()
        try:
            await asyncio.Event().wait()
        finally:
            finished.add("webhook")

    monkeypatch.setattr(adapter, "_call_api", call_api)
    monkeypatch.setattr(Bot, "handle_event", handle_event)
    async with driver.asgi.router.lifespan_context(driver.asgi):
        if with_polling:
            await asyncio.wait_for(polling.wait(), timeout=2)
        assert set(driver.bots) == ({"1", "2"} if with_polling else {"1"})
        assert webhooks == [
            {
                "url": "https://example.org/telegram",
                "secret_token": adapter.bots["1"].secret_token,
                "allowed_updates": ["message"],
            }
        ]
        async with AsyncClient(transport=ASGITransport(app=driver.asgi)) as client:
            url = webhooks[0]["url"]
            assert (await client.post(url)).status_code == 401
            response = await client.post(
                url,
                headers={
                    "X-Telegram-Bot-Api-Secret-Token": webhooks[0]["secret_token"]
                },
                json={
                    "update_id": 1,
                    "message": {
                        "message_id": 2,
                        "date": 1,
                        "chat": {"id": 42, "type": "private"},
                        "text": "hello",
                    },
                },
            )
            assert response.status_code == 204
        await asyncio.wait_for(handling.wait(), timeout=2)

    assert not driver.bots
    assert not adapter.bots
    assert finished == ({"poll", "webhook"} if with_polling else {"webhook"})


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
    delays = []
    events = asyncio.Queue()

    async def sleep(seconds):
        delays.append(seconds)

    async def call_api(bot, api, **params):
        if api == "getMe":
            return BotFullInfo.model_construct(username="test")
        if api == "getUpdates":
            offsets.append(params.get("offset"))
            if len(offsets) == 1:
                return [update]
            if len(offsets) == 2:
                raise exception.RetryAfter(retry_after=17)
            if len(offsets) == 3:
                raise exception.TooManyRequests
            raise asyncio.CancelledError
        return True

    monkeypatch.setattr(adapter, "_call_api", call_api)
    monkeypatch.setattr(bot, "handle_event", events.put)
    monkeypatch.setattr("anyio.sleep", sleep)
    with pytest.raises(asyncio.CancelledError):
        await adapter.poll(bot)
    assert bot.self_id not in adapter.bots
    assert offsets == [None, 18, 18, 18]
    assert delays == [17, 5]
    polled = await asyncio.wait_for(events.get(), timeout=2)
    assert polled.telegram_model is update

    webhook_bot = Bot(
        adapter, "456", config=BotConfig(token="456:test", is_webhook=True)
    )
    monkeypatch.setattr(webhook_bot, "handle_event", events.put)
    adapter.bot_connect(webhook_bot)
    try:
        request = Request(
            "POST",
            "https://example.org/telegram",
            headers={"X-Telegram-Bot-Api-Secret-Token": webhook_bot.secret_token},
            content=json.dumps(raw).encode(),
        )
        assert (await adapter.handle_http(request)).status_code == 204
        webhook = await asyncio.wait_for(events.get(), timeout=2)
        assert webhook.get_plaintext() == polled.get_plaintext() == "hello"
        assert webhook.get_target() == polled.get_target()
        assert webhook.telegram_model == update
    finally:
        adapter.bot_disconnect(webhook_bot)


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
    assert reply.json["result"]["input_message_content"] == {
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

    assert prompts == [{"chat_id": -100, "message_thread_id": 7, "text": "Name?"}]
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
    from nonebot.adapters.telegram.message import Audio, Photo, ChatAction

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
            "sendChatAction", {"chat_id": 1111111, "action": "typing"}, True
        )
        assert await bot.send(event, ChatAction("typing"))

        ctx.should_call_api(
            "sendMediaGroup",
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
        sent = await bot.send_to(
            chat_id=1234567890,
            message=message,
        )
        assert [item.message_id for item in sent] == [1, 2]
        assert isinstance(message[0], Photo)
        assert message[0].file == "test.jpg"
        assert isinstance(message[1], Audio)
        assert message[1].file == "test.ogg"
