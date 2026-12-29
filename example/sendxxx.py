import asyncio

from nonebot import on_command
from nonebot.adapters.telegram import Bot
from nonebot.adapters.telegram.event import MessageEvent
from nonebot.adapters.telegram.message import (
    Bold,
    Dice,
    Poll,
    Venue,
    Location,
    ChatAction,
    CustomEmoji,
)


@on_command("test_emoji").handle()
async def _(bot: Bot, event: MessageEvent):
    await bot.send(event, "🧑‍💻" + Bold("🧑‍💻") + "🧑‍💻")


# 在 /custom_emoji 后附上一个自定义表情，复用它的备用表情和 ID。
@on_command("custom_emoji").handle()
async def _(bot: Bot, event: MessageEvent):
    for segment in event.get_message():
        if isinstance(segment, CustomEmoji):
            await bot.send(event, CustomEmoji(segment.text, segment.custom_emoji_id))
            return
    await bot.send(event, "请在命令后附上一个自定义表情。")


@on_command("location").handle()
async def _(bot: Bot, event: MessageEvent):
    await bot.send(event, Location(31.2001033, 121.4326496))


@on_command("venue").handle()
async def _(bot: Bot, event: MessageEvent):
    await bot.send(
        event,
        Venue(31.2001033, 121.4326496, "NoneBot 研讨会", "上海交通大学"),
    )


@on_command("poll").handle()
async def _(bot: Bot, event: MessageEvent):
    await bot.send(
        event,
        Poll("NoneBot 3.0？", ["Breaking!", "No!", "DDL!DDL!DDL!"]),
    )


@on_command("dice").handle()
async def _(bot: Bot, event: MessageEvent):
    await bot.send(event, Dice())


@on_command("chat_action").handle()
async def _(bot: Bot, event: MessageEvent):
    await bot.send(event, ChatAction("typing"))
    await asyncio.sleep(1)
    await bot.send(event, "Typing complete!")
