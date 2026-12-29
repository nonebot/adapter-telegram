"""发送图片的示例，其他上传文件的操作同理"""

from pathlib import Path

from anyio import Path as AsyncPath
from anyio import open_file

from nonebot import on_command
from nonebot.adapters.telegram import Bot
from nonebot.adapters.telegram.event import MessageEvent
from nonebot.adapters.telegram.model import InputMediaPhoto
from nonebot.adapters.telegram.message import Photo, Document, Animation


# 将自己的 GIF 保存为工作目录下的 demo.gif。Telegram 会将动图转为 MPEG-4。
@on_command("gif").handle()
async def _(bot: Bot, event: MessageEvent):
    data = await AsyncPath("demo.gif").read_bytes()
    await bot.send(event, Animation(data))


# 以文件形式发送原始 GIF，关闭 Telegram 的自动类型检测。
@on_command("gif_file").handle()
async def _(bot: Bot, event: MessageEvent):
    await bot.send(
        event, Document(Path("demo.gif"), disable_content_type_detection=True)
    )


# 用 bytes 发送图片
@on_command("photo1").handle()
async def _(bot: Bot, event: MessageEvent):
    async with await open_file("./docs/logo.png", "rb") as f:
        await bot.send(
            event,
            Photo(("test.png", await f.read())),
        )


# 用路径发送图片
@on_command("photo2").handle()
async def _(bot: Bot, event: MessageEvent):
    await bot.send(
        event,
        Photo(Path("docs/logo.png")),
    )


# 带有注释的图片
@on_command("photo3").handle()
async def _(bot: Bot, event: MessageEvent):
    await bot.send(
        event,
        Photo(Path("docs/logo.png")) + "NoneBot",
    )


# 多张图片
@on_command("photo4").handle()
async def _(bot: Bot, event: MessageEvent):
    async with await open_file("./docs/logo.png", "rb") as f:
        await bot.send(
            event,
            Photo(("test.png", await f.read()))
            + Photo(Path("docs/logo.png"))
            + Photo(
                "https://raw.githubusercontent.com/nonebot/adapter-telegram/main/docs/logo.png"
            ),
        )


# 使用原生 API 发送图片
@on_command("photo5").handle()
async def _(bot: Bot, event: MessageEvent):
    await bot.send_photo(
        chat_id=event.chat.id, photo=Path("docs/logo.png"), caption="NoneBot"
    )


# 使用原生 API 发送多张图片
@on_command("photo6").handle()
async def _(bot: Bot, event: MessageEvent):
    async with await open_file("./docs/logo.png", "rb") as f:
        await bot.send_media_group(
            chat_id=event.chat.id,
            media=[
                InputMediaPhoto(media=("test.png", await f.read())),
                InputMediaPhoto(media=Path("docs/logo.png")),
                InputMediaPhoto(
                    media="https://raw.githubusercontent.com/nonebot/adapter-telegram/main/docs/logo.png"
                ),
            ],
        )
