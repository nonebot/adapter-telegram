import json
from typing import Any, cast
from typing_extensions import override

import anyio

from nonebot.utils import escape_tag, logger_wrapper
from nonebot.drivers import URL, Driver, Request, Response, HTTPServerSetup
from nonebot.adapters import Adapter as BaseAdapter

from .bot import Bot
from .event import Event
from .model import Update
from .config import AdapterConfig
from .request import build_request, parse_response
from .exception import ActionFailed, NetworkError

log = logger_wrapper("Telegram")


class Adapter(BaseAdapter):
    @override
    def __init__(self, driver: Driver, **kwargs: Any):
        super().__init__(driver, **kwargs)
        self.adapter_config = AdapterConfig(**self.config.model_dump())
        if any(bot.is_webhook for bot in self.adapter_config.telegram_bots):
            self.setup_http_server(
                HTTPServerSetup(
                    URL("/telegram"), "POST", self.get_name(), self.handle_http
                )
            )
            self.driver.on_shutdown(self._disconnect_webhooks)
        if self.adapter_config.telegram_bots:
            self.on_ready(self._startup)

    @classmethod
    @override
    def get_name(cls) -> str:
        return "Telegram"

    async def _startup(self) -> None:
        for config in self.adapter_config.telegram_bots:
            bot = Bot(self, Bot.get_bot_id_by_token(config.token), config=config)
            if config.is_webhook:
                await self._connect(bot)
            else:
                self.driver.task_group.start_soon(self.poll, bot)

    async def _disconnect_webhooks(self) -> None:
        for bot in tuple(self.bots.values()):
            if cast(Bot, bot).bot_config.is_webhook:
                self.bot_disconnect(bot)

    async def _connect(self, bot: Bot) -> None:
        mode = "webhook" if bot.bot_config.is_webhook else "long polling"
        log("INFO", f"Setting up {mode} for bot {bot.self_id}")
        me = await bot.get_me()
        bot.username = me.username
        bot.active_usernames = {name.lower() for name in me.active_usernames or ()}
        await bot.delete_webhook()
        if bot.bot_config.is_webhook:
            await bot.set_webhook(
                url=f"{self.adapter_config.telegram_webhook_url}/telegram",
                secret_token=bot.secret_token,
                allowed_updates=bot.bot_config.allowed_updates,
            )
        self.bot_connect(bot)

    async def _handle_update(
        self, bot: Bot, update: Update | dict[str, object]
    ) -> None:
        try:
            event = Event.from_update(update)
            await bot.handle_event(event)
        except Exception as e:
            # 单条更新处理失败时，保持 Driver 中其他机器人的任务运行。
            log("ERROR", f"Failed to handle update for bot {bot.self_id}", e)

    async def poll(self, bot: Bot) -> None:
        try:
            await self._connect(bot)
        except Exception as e:
            log("ERROR", f"Setup for bot {bot.self_id} failed", e)
            return

        offset = None
        try:
            while True:
                try:
                    updates = await bot.get_updates(
                        offset=offset,
                        timeout=30,
                        allowed_updates=bot.bot_config.allowed_updates,
                    )
                except Exception as e:
                    log("ERROR", f"Get updates for bot {bot.self_id} failed", e)
                    retry_after = e.retry_after if isinstance(e, ActionFailed) else None
                    await anyio.sleep(retry_after if retry_after is not None else 5)
                    continue

                for update in updates:
                    self.driver.task_group.start_soon(self._handle_update, bot, update)
                    offset = update.update_id + 1
        finally:
            self.bot_disconnect(bot)

    async def handle_http(self, request: Request) -> Response:
        token = request.headers.get("X-Telegram-Bot-Api-Secret-Token")
        for bot in self.bots.values():
            bot = cast(Bot, bot)
            if bot.secret_token == token:
                if request.content:
                    self.driver.task_group.start_soon(
                        self._handle_update, bot, json.loads(request.content)
                    )
                return Response(204)
        return Response(401)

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
