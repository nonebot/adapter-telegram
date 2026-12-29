import json
from typing import Any, cast
import asyncio
from os.path import isfile
from typing_extensions import override

import anyio
from pydantic import BaseModel
from pydantic_core import to_json

from nonebot.utils import UNSET, escape_tag, logger_wrapper
from nonebot.drivers import (
    URL,
    DEFAULT_TIMEOUT,
    Driver,
    Request,
    Timeout,
    Response,
    HTTPServerSetup,
)
from nonebot.adapters import Adapter as BaseAdapter

from .bot import Bot
from .event import Event
from .config import AdapterConfig
from .exception import ActionFailed, NetworkError, ApiNotAvailable

# Only file parameters may interpret strings as local paths. In particular,
# `sticker` in deleteStickerFromSet and similar methods is always a file_id.
_FILE_PARAMS = {
    "setWebhook": {"certificate"},
    "sendPhoto": {"photo"},
    "sendLivePhoto": {"live_photo", "photo"},
    "sendAudio": {"audio", "thumbnail"},
    "sendDocument": {"document", "thumbnail"},
    "sendVideo": {"video", "thumbnail", "cover"},
    "sendAnimation": {"animation", "thumbnail"},
    "sendVoice": {"voice"},
    "sendVideoNote": {"video_note", "thumbnail"},
    "setChatPhoto": {"photo"},
    "sendSticker": {"sticker"},
    "uploadStickerFile": {"sticker"},
    "setStickerSetThumbnail": {"thumbnail"},
}
_FILE_FIELDS = {"media", "thumbnail", "cover", "photo", "animation", "video", "sticker"}


async def _prepare_params(
    api: str, data: dict[str, Any]
) -> tuple[dict[str, str], dict[str, tuple[str, bytes]]]:
    files: dict[str, tuple[str, bytes]] = {}
    direct_fields = _FILE_PARAMS.get(api, ())

    async def encode(value: Any, key: str = "", *, direct: bool = False) -> Any:
        if isinstance(value, BaseModel):
            value = value.model_dump(by_alias=True, exclude_none=True)
        if isinstance(value, dict):
            return {k: await encode(v, k) for k, v in value.items() if v is not None}
        if isinstance(value, list):
            return [await encode(item) for item in value]

        if key not in (direct_fields if direct else _FILE_FIELDS):
            return value
        if isinstance(value, str):
            if "://" in value or not await anyio.to_thread.run_sync(isfile, value):
                return value
            path = anyio.Path(value)
            value = (path.name, await path.read_bytes())

        # Multipart part names are independent of filenames, which can repeat.
        part = key if direct else f"upload{len(files)}"
        if isinstance(value, bytes):
            suffix = ".gif" if value.startswith((b"GIF87a", b"GIF89a")) else ""
            value = (part + suffix, value)
        files[part] = value
        return None if direct else f"attach://{part}"

    params = {}
    for key, value in data.items():
        if value is None:
            continue
        value = await encode(value, key, direct=True)
        if value is not None:
            params[key] = value if isinstance(value, str) else to_json(value).decode()
    return params, files


log = logger_wrapper("Telegram")


class Adapter(BaseAdapter):
    @override
    def __init__(self, driver: Driver, **kwargs: Any):
        super().__init__(driver, **kwargs)
        self.adapter_config = AdapterConfig(**self.config.model_dump())
        self.tasks: set[asyncio.Task] = set()
        self.setup()

    @classmethod
    @override
    def get_name(cls) -> str:
        return "Telegram"

    async def __handle_update(self, bot: Bot, update: dict[str, Any]):
        try:
            event = Event.parse_event(update)
        except Exception as e:
            log("ERROR", f"Error when parsing event {update}", e)
            return

        log(
            "DEBUG",
            escape_tag(
                str(event.model_dump(exclude_none=True, exclude={"telegram_model"}))
            ),
        )
        await bot.handle_event(event)

    async def __bot_pre_setup(self, bot: Bot):
        me = await bot.get_me()
        bot.username = me.username
        bot.active_usernames = {name.lower() for name in me.active_usernames or ()}
        log("INFO", "Delete old webhook")
        await bot.delete_webhook()

    def setup_webhook(self, bot: Bot):
        @self.on_ready
        async def _():
            try:
                await self.__bot_pre_setup(bot)
                log("INFO", "Set new webhook")
                await bot.set_webhook(
                    url=f"{self.adapter_config.telegram_webhook_url}/telegram",
                    secret_token=bot.secret_token,
                    allowed_updates=bot.bot_config.allowed_updates,
                )
                self.bot_connect(bot)
            except Exception as e:
                log("ERROR", f"Setup for bot {bot.self_id} failed", e)
                raise

    async def poll(self, bot: Bot):
        try:
            await self.__bot_pre_setup(bot)
            log("INFO", "Start poll")
            self.bot_connect(bot)
        except Exception as e:
            log("ERROR", f"Setup for bot {bot.self_id} failed", e)
            raise

        update_offset = None
        while True:
            try:
                updates = await bot.get_updates(
                    offset=update_offset,
                    timeout=30,
                    allowed_updates=bot.bot_config.allowed_updates,
                )
                if update_offset is not None:
                    for update in updates:
                        update_offset = update.update_id + 1
                        task = asyncio.create_task(
                            self.__handle_update(
                                bot, update.model_dump(by_alias=True, exclude_none=True)
                            )
                        )
                        self.tasks.add(task)
                        task.add_done_callback(self.tasks.discard)
                elif updates:
                    update_offset = updates[0].update_id
            except Exception as e:
                log("ERROR", f"Get updates for bot {bot.self_id} failed", e)
                await asyncio.sleep(5)

    def setup_polling(self, bot: Bot):
        @self.on_ready
        async def _():
            task = asyncio.create_task(self.poll(bot))
            self.tasks.add(task)
            task.add_done_callback(self.tasks.discard)

        @self.driver.on_shutdown
        async def _():
            for task in self.tasks:
                if not task.done():
                    task.cancel()
            await asyncio.gather(*self.tasks, return_exceptions=True)

    async def handle_http(self, request: Request) -> Response:
        token = request.headers.get("X-Telegram-Bot-Api-Secret-Token")
        for bot in self.bots.values():
            bot = cast(Bot, bot)
            if bot.secret_token == token:
                if request.content:
                    update: dict = json.loads(request.content)
                    task = asyncio.create_task(self.__handle_update(bot, update))
                    self.tasks.add(task)
                    task.add_done_callback(self.tasks.discard)
                return Response(204)
        return Response(401)

    def setup(self) -> None:
        if list(filter(lambda b: b.is_webhook, self.adapter_config.telegram_bots)):
            self.setup_http_server(
                HTTPServerSetup(
                    URL("/telegram"),
                    "POST",
                    self.get_name(),
                    self.handle_http,
                )
            )
        for bot_config in self.adapter_config.telegram_bots:
            bot = Bot(
                self,
                Bot.get_bot_id_by_token(bot_config.token),
                config=bot_config,
            )
            if bot_config.is_webhook:
                self.setup_webhook(bot)
            else:
                self.setup_polling(bot)

    @override
    async def _call_api(self, bot: Bot, api: str, **data) -> Any:
        # 将方法名称改为驼峰式
        api = api.split("_", maxsplit=1)[0] + "".join(
            s.capitalize() for s in api.split("_")[1:]
        )
        request_timeout = UNSET
        if api == "getUpdates":
            timeout = data.get("timeout")
            if not isinstance(timeout, bool) and isinstance(timeout, int | float):
                # Telegram timeout is server-side long polling; the HTTP read
                # timeout must be slightly longer.
                request_timeout = Timeout(
                    total=DEFAULT_TIMEOUT.total,
                    connect=DEFAULT_TIMEOUT.connect,
                    read=float(timeout) + 5,
                )

        data, files = await _prepare_params(api, data)
        log("DEBUG", f"Calling API <y>{api}</y>")
        log("DEBUG", f"Calling API <y>{escape_tag(str(data))}</y>")
        test = "/test" if bot.bot_config.is_test else ""
        request = Request(
            "POST",
            f"{bot.bot_config.api_server}bot{bot.bot_config.token}{test}/{api}",
            data=data if files else None,
            json=data if not files else None,
            files=files,  # type: ignore
            timeout=request_timeout,
            proxy=self.adapter_config.proxy,
        )
        try:
            response = await self.request(request)
        except Exception as e:
            raise NetworkError("HTTP request failed") from e

        if not response.content:
            raise ValueError("Empty response")
        if 200 <= response.status_code < 300:
            return json.loads(response.content)["result"]
        if 400 <= response.status_code < 404:
            raise ActionFailed(json.loads(response.content)["description"])
        if response.status_code == 404:
            raise ApiNotAvailable
        raise NetworkError(
            f"Received unexpected {response.status_code} {response.content}"
        )
