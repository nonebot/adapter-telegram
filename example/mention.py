"""
@某个用户的示例
"""

from nonebot import on_command
from nonebot.adapters.telegram import Bot
from nonebot.adapters.telegram.event import GroupMessageEvent, PrivateMessageEvent
from nonebot.adapters.telegram.message import Mention, TextLink, TextMention

# ChannelPostEvent 没有 from 字段
MessageEventHasUser = PrivateMessageEvent | GroupMessageEvent


@on_command("mention").handle()
async def _(bot: Bot, event: MessageEventHasUser):
    # 获取一个 User 对象，这里从 event 获取用户的 User 对象
    user = event.from_
    if user is None:
        return

    # 获取用户名
    username = user.username

    if username:
        await bot.send(event, Mention(f"@{username}"))

        # Mention 与其它消息用空格隔开
        # @ 之前若与其他消息相连，则 Telegram 不会识别其为 mention
        # @ 之后若有其他消息相连，则 Telegram 会将后面的消息也识别为 username 的一部分
        await bot.send(event, "first part " + Mention(f"@{username}") + " second_part")

    else:
        # 当用户没有用户名时，请使用 text_link 或 text_mention 进行 @
        lastname = f" {user.last_name}" if user.last_name else ""
        nick = f"{user.first_name}{lastname}"

        # text_link
        await bot.send(
            event,
            "Hello, " + TextLink(nick, f"tg://user?id={user.id}") + "!",
        )

        # text_mention
        await bot.send(event, TextMention(nick, user) + ", How are you?")
        # TextMention 的文本可以自定义
        await bot.send(event, TextMention("anytext", user))
