from pathlib import Path

import anyio
from httpx import AsyncClient

from nonebot import on_command
from nonebot.adapters.telegram import Bot
from nonebot.adapters.telegram.event import MessageEvent
from nonebot.adapters.telegram.message import Media, Message

DATA_PATH = Path.cwd() / "download"
if not DATA_PATH.exists():
    DATA_PATH.mkdir(parents=True)


@on_command("download").handle()
async def _(bot: Bot, event: MessageEvent):
    message = event.get_message()
    if reply := event.reply_to_message:
        message = message + Message.from_telegram(reply)
    for seg in message:
        if isinstance(seg, Media) and isinstance(seg.file, str):
            file = await bot.get_file(file_id=seg.file)
            file_path = file.file_path
            if not file_path:
                return

            if await anyio.Path(file_path).exists():
                # 本地搭建的 Telegram Bot API 会传给你本地的文件路径
                data = await anyio.Path(file_path).read_bytes()

            else:
                config = bot.bot_config
                test = "/test" if config.is_test else ""
                url = f"{config.api_server}file/bot{config.token}{test}/{file_path}"
                async with AsyncClient() as c:
                    data = (await c.get(url)).content

            await anyio.Path(DATA_PATH / file_path).write_bytes(data)
