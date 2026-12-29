import json
from typing import Any, cast
import asyncio
from typing_extensions import override

from nonebot.utils import escape_tag, logger_wrapper
from nonebot.drivers import URL, Driver, Request, Response, HTTPServerSetup
from nonebot.adapters import Adapter as BaseAdapter

from .bot import Bot
from .event import Event
from .model import Update
from .config import AdapterConfig
from .request import build_request, parse_response
from .exception import NetworkError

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

    def _dispatch_update(self, bot: Bot, update: Update | dict[str, object]) -> None:
        task = asyncio.create_task(self.__handle_update(bot, update))
        self.tasks.add(task)
        task.add_done_callback(self.tasks.discard)

    async def __handle_update(self, bot: Bot, update: Update | dict[str, object]):
        try:
            event = Event.from_update(update)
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
                for update in updates:
                    self._dispatch_update(bot, update)
                    update_offset = update.update_id + 1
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
                    self._dispatch_update(bot, json.loads(request.content))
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
    async def _call_api(self, bot: Bot, api: str, **data: object) -> object:
        request = await build_request(
            bot.bot_config, api, data, proxy=self.adapter_config.proxy
        )
        log("DEBUG", f"Calling API <y>{escape_tag(api)}</y>")
        try:
            response = await self.request(request)
        except Exception as e:
            raise NetworkError("HTTP request failed") from e
        return parse_response(response)
