# Telegram Adapter 使用指南

本文默认你使用 `nb init` 创建了一个空的 bootstrap 项目。

## 安装适配器

```shell
nb adapter install nonebot-adapter-telegram
```

## 迁移到 Bot API 10.5

适配器按 [Telegram Bot API 10.5](https://core.telegram.org/bots/api-changelog#november-22-2026) 提供接口。使用自建 Bot API 服务时，请同步升级服务端。Python 最低版本为 3.11，Pydantic 最低版本为 2.7。

Python 方法保留蛇形命名，参数统一按关键字传入，返回值按方法签名解析。`bot.call_api()` 直接使用 Telegram 官方方法名，返回原始结果。例如：

```python
file = await bot.get_file(file_id=file_id)
print(file.file_unique_id)

raw = await bot.call_api("getFile", file_id=file_id)
print(raw["file_unique_id"])
```

两种调用都会执行 NoneBot API Hook。生成的方法在 Hook 执行完毕后解析结果。使用 `on_calling_api` 或 `on_called_api` 的插件请同步更新 `api` 判断，例如将 `api == "send_message"` 改为 `api == "sendMessage"`。尚未收录的新接口也可以通过 `bot.call_api()` 调用。

需要分步构造参数时，可以从 `nonebot.adapters.telegram.params` 导入对应的 `TypedDict`。编辑器能补全参数名，Pyright 会检查必填项和参数类型：

```python
from nonebot.adapters.telegram.params import SendMessageParams

params: SendMessageParams = {"chat_id": chat_id, "text": "你好"}
if silent:
    params["disable_notification"] = True
await bot.send_message(**params)
```

带参数的方法在运行时使用 `**kwargs` 接收参数，必填项由静态类型检查器和 Telegram 服务端检查。可选参数传入 `None` 时，生成的方法会在执行 Hook 前省略该字段。

- `bot.get_me()` 返回 `BotFullInfo`，机器人功能开关从 `User` 移至这里。适配器会识别 `active_usernames` 中的群聊指名命令。
- `event.reply_to_message` 是 Telegram 的 `model.Message`，可以直接读取 `.text`、`.from_` 等字段。`event.telegram_model` 保留原始 `Update` 的结构。
- 回复消息使用 `Reply(message_id)` 或 `reply_parameters=ReplyParameters(message_id=...)`。投票的正确选项改用 `correct_option_ids` 列表。
- 接收访客消息时，`bot.send(event, "你好")` 会通过 `answerGuestQuery` 回答。其他结果类型可以直接用 `bot.answer_guest_query(guest_query_id=..., result=...)`。

## 处理 API 异常

从 `nonebot.adapters.telegram.exception` 导入异常类。生成的方法和 `bot.call_api()` 使用同一套异常，`on_called_api` Hook 也能拿到对应的异常对象。

Telegram 返回操作失败时，可以按类型捕获。以下异常都继承 `ActionFailed`：

| 异常 | 含义 |
| --- | --- |
| `BadRequest` | 请求无效（400）。群组升级为超级群时，抛出子类 `ChatMigrated`，可读取新聊天 ID `migrate_to_chat_id`。 |
| `Unauthorized` | 机器人身份验证失败（401）。 |
| `Forbidden` | 机器人无权执行该操作（403）。 |
| `Conflict` | 请求冲突（409），例如多个客户端同时拉取更新。 |
| `TooManyRequests` | 触发限流（429）。Telegram 指定等待时间时，抛出子类 `RetryAfter`，可读取等待秒数 `retry_after`。 |
| `ServerError` | Telegram 服务端错误（5xx）。 |

```python
from nonebot.adapters.telegram.exception import RetryAfter, ChatMigrated

try:
    await bot.send_message(chat_id=chat_id, text="你好")
except RetryAfter as exc:
    print(f"请在 {exc.retry_after} 秒后重试")
except ChatMigrated as exc:
    print(f"群组已迁移，请更新聊天 ID 为 {exc.migrate_to_chat_id}")
```

普通 API 调用由插件决定是否重试。长轮询遇到 `RetryAfter` 时会按指定秒数等待，再从原来的偏移量继续。

- 其他 Telegram 操作错误抛出 `ActionFailed`。API 端点（404）或当前发送方式不可用时抛出 `ApiNotAvailable`。两者都继承 `ApiError`，保留 Telegram 返回的 `error_code`、`description` 和 `parameters`（`ResponseParameters` 或 `None`）。
- HTTP 请求失败、响应为空或格式异常时抛出 `NetworkError`。收到 HTTP 响应时可读取 `status_code`，连接失败时可通过 `__cause__` 查看原始异常。

## 事件和回复目标

轮询和 Webhook 都通过 `Event.from_update(update)` 构造事件，支持 `model.Update` 和原始更新字典。`Event.parse_event(raw)` 仍可用于解析字典。事件类继续从 `nonebot.adapters.telegram.event` 导入。

处理函数可以通过参数类型选择事件范围：

- `BaseMessageEvent` 包含新消息 `MessageEvent` 和编辑消息 `EditedMessageEvent`，都提供 `message` 和 `original_message`。
- 按聊天场景接收新消息和编辑消息，可用 `PrivateChatEvent`（私聊）、`GroupChatEvent`（群聊）、`ForumTopicEvent`（群内论坛话题）或 `ChannelEvent`（频道）。`ForumTopicEvent` 也属于 `GroupChatEvent`。业务消息和访客消息沿用专属事件类型。
- `ChatNoticeEvent` 表示带有 `chat` 的顶层通知，例如群成员变动和消息反应。置顶、入群等通过消息传递的服务通知属于 `ServiceMessageEvent`。两者都属于 `NoticeEvent`。

`event.get_user()` 返回触发事件的 `model.User`。以频道身份操作等没有对应用户的场景会返回 `None`，此时 `event.get_user_id()` 仍会抛出 `ValueError`。

通常直接调用 `await bot.send(event, message)`。适配器会沿用原聊天、业务连接和话题。需要区分回复方式时，使用 `event.get_target()`：

```python
from nonebot.adapters.telegram.event import ChatTarget, GuestTarget

match event.get_target():
    case ChatTarget(chat_id=chat_id):
        await bot.send(event, f"当前聊天：{chat_id}")
    case GuestTarget():
        await bot.send(event, "收到访客消息")
    case None:
        return
```

按钮回调的回复目标来自按钮所在的消息，会话身份来自点击按钮的用户。群聊中的 `got` 会等待同一用户在同一话题回复。仅有 `inline_message_id` 的回调使用 `bot.answer_callback_query` 回应。

## 使用强类型消息段

从 `nonebot.adapters.telegram.message` 导入具体类型，直接构造消息段并用 `+` 组合：

```python
from pathlib import Path

from nonebot.adapters.telegram.message import Bold, Photo, Reply, Text, Video

await bot.send(event, Reply(event.message_id) + Photo(Path("photo.jpg")) + Bold("说明"))
await bot.send(event, Video("video_file_id", cover=Path("cover.jpg")) + Text("视频"))
```

本地文件请用 `pathlib.Path`。字符串表示 Telegram `file_id` 或 URL，字节上传可用 `bytes` 或 `(文件名, bytes)`。原生 API 的嵌套附件请使用对应的协议模型，例如 `send_media_group` 的 `media` 列表中使用 `InputMediaPhoto(media=Path("photo.jpg"))`，参见[相册示例](./example/photo.py)。

| 旧写法 | 新写法 |
| --- | --- |
| `File.photo("logo.png")` | `Photo(Path("logo.png"))` |
| `Entity.bold("标题")` | `Bold("标题")` |
| `MessageSegment.location(31.2, 121.4)` | `Location(31.2, 121.4)` |
| `MessageSegment.poll("选择", ["A", "B"], type="quiz")` | `Poll("选择", ["A", "B"], poll_type="quiz")` |
| `Reply.reply(123)` | `Reply(123)` |

接收消息时可以直接匹配类型和字段，也可以继续用 `message["photo"]` 筛选：

```python
for segment in event.get_message():
    match segment:
        case Photo(file=file_id):
            await bot.send(event, Photo(file_id))
        case Video(file=file_id, cover=cover):
            await bot.send(event, Video(file_id, cover=cover))
```

`Photo`、`Video`、`LivePhoto`、`Audio` 和 `Document` 属于 `AlbumMedia`。组合多个媒体段会发送相册；音频或文档需要各自同类组图。`media_group_caption_index` 指定哪一项携带说明文字，默认是第一项。

## 申请一个 Telegram 机器人

首先你需要有一个 Telegram 帐号，添加 [BotFather](https://t.me/botfather) 为好友。

接着，向它发送 `/newbot` 指令，按要求回答问题。

如果你成功创建了一个机器人，BotFather 会发给你机器人的 token：

```plain
1234567890:ABCDEFGHIJKLMNOPQRSTUVWXYZABCDEFGHI
```

将这个 token 填入 NoneBot 的 `env` 文件：

```dotenv
telegram_bots = [{"token": "1234567890:ABCDEFGHIJKLMNOPQRSTUVWXYZABCDEFGHI"}]
```

> [!IMPORTANT]
> 如果你需要让你的 Bot 响应除了 `/` 开头之外的消息，你需要向 BotFather 发送 `/setprivacy` 并选择 `Disable`。
>
> 如果你需要让你的 Bot 接收 inline query，你还需要向 BotFather 发送 `/setinline`。

## 配置 NoneBot

### 配置驱动器

NoneBot 默认选择的驱动器为 FastAPI，它是一个服务端类型驱动器（ReverseDriver），而 Telegram 适配器至少需要一个客户端类型驱动器（ForwardDriver），所以你需要额外安装其他驱动器。

HTTPX 是推荐的客户端类型驱动器，你可以使用 nb-cli 进行安装。

```shell
nb driver install httpx
```

别忘了在环境文件中写入配置：

```dotenv
driver=~fastapi+~httpx
```

### 使用代理

如果运行 NoneBot 的服务器位于中国大陆，那么你可能需要配置代理，否则将无法调用 Telegram 提供的任何 API。

```dotenv
telegram_proxy = "http://127.0.0.1:10809"
```

> [!IMPORTANT]
> 如果你的代理使用 socks 协议，你需要安装 httpx\[socks\]。

### 使用 Telegram 测试环境

默认连接生产环境。按照 [Telegram 官方指南](https://core.telegram.org/bots/features#creating-a-bot-in-the-test-environment) 在测试环境创建机器人后，填入测试机器人的 token，并为它设置 `is_test`：

```dotenv
telegram_bots = [{"token": "1234567890:ABCDEFGHIJKLMNOPQRSTUVWXYZABCDEFGHI", "is_test": true}]
```

测试环境的文件下载地址也需要在 token 后加上 `/test`，参见[下载示例](./example/download.py)。

### 订阅更新类型

`allowed_updates` 对 Long polling 和 Webhook 都生效。省略时沿用 Telegram 上次保存的设置。传入空列表时，Telegram 默认发送除 `chat_member`、`message_reaction` 和 `message_reaction_count` 以外的更新。要接收这些事件，请显式列出需要的全部类型，例如：

```dotenv
telegram_bots = [{"token": "1234567890:ABCDEFGHIJKLMNOPQRSTUVWXYZABCDEFGHI", "allowed_updates": ["message", "callback_query", "message_reaction"]}]
```

### 使用 Long polling 获取事件（推荐）

每个机器人默认使用 Long polling。可以在同一个 `telegram_bots` 列表中混用两种模式，为需要 Webhook 的机器人设置 `is_webhook = true`。

### 使用 Webhook 获取事件（不推荐）

> [!WARNING]
> 如果你坚持使用此方式获取更新，请确保自己掌握基本的服务器运维知识。

<details><summary>点击展开</summary>
<p>

Telegram Bot 的 webhook 必须使用 https 协议，所以你需要公网 IP、域名，以及 TLS 证书，并通过反向代理等方式使 NoneBot 能够接受到来自 Telegram 服务器的 webhook 消息。

在 `env` 文件中填写公网地址。适配器会自动追加 `/telegram`，并通过 Telegram 的 `secret_token` 区分共用该地址的机器人：

```dotenv
telegram_bots = [{"token": "1234567890:ABCDEFGHIJKLMNOPQRSTUVWXYZABCDEFGHI", "is_webhook": true}]
telegram_webhook_url = "https://yourdomain.com"
```

</p>
</details>

## 第一次对话

新建或打开 `bot.py`，填入：

```python
import nonebot
from nonebot.adapters.telegram import Adapter as TelegramAdapter

nonebot.init()
app = nonebot.get_asgi()

driver = nonebot.get_driver()
driver.register_adapter(TelegramAdapter)

nonebot.load_builtin_plugins("echo")

if __name__ == "__main__":
    nonebot.logger.warning(
        "Always use `nb run` to start the bot instead of manually running!"
    )
    nonebot.run(app="__mp_main__:app")
```

接着：

```shell
nb run
```

现在，你可以私聊自己的 Telegram Bot `/echo hello world`，不出意外的话，它将回复你 `hello world`。

## FAQ（常见问题解答）

- 如何发图/回复/下载文件？  
  **看[示例](./example)**，示例里没有可以提 Issue。
- 如何发送 GIF？
  用 `Animation(data)` 发送动图，也可以传入 `("demo.gif", data)` 指定文件名。[Telegram 会把 GIF 动图转成 MPEG-4](https://telegram.org/blog/gif-revolution)。如需发送原文件，用 `Document(("demo.gif", data), disable_content_type_detection=True)`。参见 [GIF 示例](./example/photo.py)。
- 如何发送 Emoji？
  普通表情直接写进字符串。自定义表情用 `CustomEmoji(text, custom_emoji_id)`，其中 `text` 是备用的普通表情。参见[发送示例](./example/sendxxx.py)和 [Telegram 的使用条件](https://core.telegram.org/bots/api#formatting-options)。
- 点击按钮后如何用 `got` 继续提问？
  当 `CallbackQueryEvent` 带有 `message` 时，`got` 会在原聊天中发送提示，群聊里由点击按钮的用户在同一话题中回复。对于仅带 `inline_message_id` 的回调，Telegram 未提供聊天地址，可用 `bot.answer_callback_query(callback_query_id=event.id, text="...")` 回应点击。
- 日志里有一堆 NetworkError 怎么办？  
  请检查网络、代理和自建 API 服务的响应，参见[处理 API 异常](#处理-api-异常)。
