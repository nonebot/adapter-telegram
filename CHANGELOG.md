# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### 请求与连接管理

- Telegram 操作失败时可按 `ActionFailed` 的子类分别捕获请求无效、认证失败、权限不足、冲突、限流和服务端错误。`ApiError` 保留 `error_code`、`description` 和 `parameters`。
- `ChatMigrated` 提供新聊天 ID `migrate_to_chat_id`，`RetryAfter` 提供等待秒数 `retry_after`。长轮询会按指定时间等待后继续。
- 空响应和格式异常统一抛出 `NetworkError`，可通过 `status_code` 查看 HTTP 状态码。详见[处理 API 异常](./MANUAL.md#处理-api-异常)。
- `request.py` 负责请求编码和响应解析，`upload.py` 为 `InputFile` 提供附件序列化和文件读取，继续通过 NoneBot Driver 发送请求。
- JSON 请求保留数字、布尔值、数组和对象的原生类型。上传文件时使用 multipart 表单，协议模型中的 `InputFile` 字段自动生成 `attach://` 引用。
- 由 NoneBot Driver 管理轮询和事件处理任务。关闭时，适配器会断开每个机器人的连接，纯 Webhook 和混合模式下的后台任务都会随 Driver 退出。

### 事件系统

- 新增 `Event.from_update()`，轮询直接复用已解析的 `Update`，首批更新立即分发。
- 插件可用 `BaseMessageEvent` 同时接收新消息和编辑消息，用 `ChatNoticeEvent` 接收带聊天上下文的顶层通知。`event.get_user()` 返回触发事件的 Telegram 用户或 `None`。
- 新增 `PrivateChatEvent`、`GroupChatEvent`、`ForumTopicEvent` 和 `ChannelEvent`，支持按聊天场景同时匹配新消息和编辑消息。
- 新增 `event.get_target()`，返回 `ChatTarget`、`GuestTarget` 或 `None`。消息、服务通知和按钮回调共用聊天及话题路由规则。
- 事件按消息、通知、请求和 Inline 拆分模块，原有事件类仍从 `nonebot.adapters.telegram.event` 导入。

### API 自动生成

- 直接从 Telegram 官方文档生成模型、请求参数类型和异步方法。每日检查上游变更，发现差异后自动提交更新 PR。
- 原生方法通过 `TypedDict` 和 `Unpack` 提供关键字参数补全及静态检查。运行时签名改为 `**kwargs`，插件可从 `nonebot.adapters.telegram.params` 导入各方法的参数类型。
- **破坏性变更**：`bot.call_api()` 和 NoneBot API Hook 统一使用 Telegram 官方方法名。`bot.call_api("getMe")` 返回原始字典，需要 `BotFullInfo` 对象时使用 `bot.get_me()`。

### 强类型消息段

- **破坏性变更**：用 `Photo`、`Video`、`Bold`、`Reply` 等具体类型替代静态工厂。收发共用消息段类型，支持属性访问、模式匹配及 `message["photo"]` 筛选。
- **破坏性变更**：本地文件改用 `pathlib.Path`，字符串仅表示 `file_id` 或 URL。详见[消息段迁移示例](./MANUAL.md#使用强类型消息段)。

### 适配 Telegram Bot API 10.5

- 更新 Bot API 方法、数据模型和事件，支持富消息、动态照片、付费媒体、清单、组件及访客消息。轮询和 Webhook 可按机器人配置 `allowed_updates`。
- 支持嵌套媒体上传和同名附件。发送消息时保留业务连接、私聊话题和频道私信话题。
- **破坏性变更**：原生 API 方法改用关键字参数，`get_me()` 返回 `BotFullInfo`，`reply_to_message` 使用 Telegram 消息模型。Pydantic 最低版本提升至 2.7。详见[迁移说明](./MANUAL.md)。

## [0.1.0] - 2026-12-29

首个正式版。以下变更相对于 `0.1.0b21`。

### 升级说明

- 最低 Python 版本提升至 3.11，测试覆盖 Python 3.11–3.15。运行环境需要 NoneBot 2.5+ 和 Pydantic 2。([#93](https://github.com/nonebot/adapter-telegram/pull/93))

### 新功能

- 为单个机器人配置 `is_test` 即可连接 Telegram 测试环境。([#86](https://github.com/nonebot/adapter-telegram/pull/86))
- 带有原消息的按钮回调支持使用 `got` 继续会话，群聊中按用户和论坛话题匹配回复。([#95](https://github.com/nonebot/adapter-telegram/pull/95))

### Bug 修复

- 群聊中指向当前机器人的 `/command@username` 可按 `/command` 匹配，保留参数和原始消息。([#91](https://github.com/nonebot/adapter-telegram/pull/91))
- 修复媒体和内联消息模型对 `Markdown`、`HTML` 解析模式的校验。([#94](https://github.com/nonebot/adapter-telegram/pull/94))
- 为无文件名的 GIF 字节上传补充 `.gif` 扩展名，并新增 GIF 和自定义表情发送示例。([#96](https://github.com/nonebot/adapter-telegram/pull/96))

### 开发工具

- 使用 Pydantic 2 序列化请求参数。改用 uv 管理依赖、构建和发布，统一使用 Ruff 检查和格式化代码，保留 Pyright 类型检查。([#92](https://github.com/nonebot/adapter-telegram/pull/92)、[#94](https://github.com/nonebot/adapter-telegram/pull/94))

## [0.1.0-beta.16] - 2024-02-07

🚨 这将是是后一个 pydantic 1.x 的版本，下一个版本将会升级到 pydantic 2.x

### 🐛 Bug 修复

- 使用 parse_obj_as 解析 InputMedia 泛型 [@AzideCupric](https://github.com/AzideCupric) ([#62](https://github.com/nonebot/adapter-telegram/pull/62))

## [0.1.0-beta.15] - 2024-01-24

### 🐛 Bug 修复

- 修复 edit_message_media缺少对media的处理的问题 [@canxin121](https://github.com/canxin121) ([#50](https://github.com/nonebot/adapter-telegram/pull/50))
- 使用 on_ready 替代 on_startup

### 🚀 新功能

- 适配 Telegram Bot API 6.8
- 适配 Telegram Bot API 6.9
- 适配 Telegram Bot API 7.0
- 使用新的 Reply.reply 消息段回复消息

## [0.1.0-beta.14] - 2023-06-30

### 🐛 Bug 修复

- 修复 无法使用 url 发送文件的问题 [@Ailitonia](https://github.com/Ailitonia) ([#45](https://github.com/nonebot/adapter-telegram/pull/45))

## [0.1.0-beta.13] - 2023-06-01

### 🐛 Bug 修复

- 修复 send_to 的 chat_id 类型注解 [@lgc2333](https://github.com/lgc2333) ([#40](https://github.com/nonebot/adapter-telegram/pull/40))
- 修复 setup 报错后仍继续运行的问题

## [0.1.0-beta.12] - 2023-05-21

### 🐛 Bug 修复

- 修复 Bot.__init__ 的参数问题 [@lgc2333](https://github.com/lgc2333) ([#39](https://github.com/nonebot/adapter-telegram/pull/39))

### 📝 文档

- 调整一些调用示例 [@lgc2333](https://github.com/lgc2333) ([#38](https://github.com/nonebot/adapter-telegram/pull/38))

## [0.1.0-beta.11] - 2023-05-12

### 🚀 新功能

- 适配 Telegram Bot API 6.7
- Bot.send 新增 `media_group_caption_index` 参数[@lgc2333](https://github.com/lgc2333) ([#31](https://github.com/nonebot/adapter-telegram/pull/31))
- 使用 bytes 发送文件时可自定义文件名 [@lgc2333](https://github.com/lgc2333) ([#31](https://github.com/nonebot/adapter-telegram/pull/31))

### 🐛 Bug 修复

- 更正 `thumb` 为 `thumbnail` [@lgc2333](https://github.com/lgc2333) ([#26](https://github.com/nonebot/adapter-telegram/pull/26))
- 不存在 WebHook 模式的 Bot 时不使用服务端型驱动器
- 修复将 `ForumTopicMessageEvent` 错误解析成 `GroupMessageEvent` 的问题
- 修复 `PinnedMessageEvent` 在频道中解析失败的问题 [@lgc2333](https://github.com/lgc2333) ([#30](https://github.com/nonebot/adapter-telegram/pull/30))

### 📝 文档

- 修复下载文件的示例
- 新增@用户的示例 [@applenana](https://github.com/applenana) ([#34](https://github.com/nonebot/adapter-telegram/pull/34))

## [0.1.0-beta.10] - 2023-04-10

### 🚀 新功能

- 为回复消息的 MessageEvent 检测 to_me

## [0.1.0-beta.9] - 2023-03-19

### 🚀 新功能

- 为非私聊的 MessageEvent 检测 to_me
- 适配 Telegram Bot API 6.6

### 🐛 Bug 修复

- 修复 Message 处理时的 KeyError

## [0.1.0-beta.8] - 2023-02-10

### 💥 破坏性变更

- WebHook 模式下自动生成 secret_token ([#22](https://github.com/nonebot/adapter-telegram/issues/22))

### 🚀 新功能

- 新增更多 NoticeEvent
- 更好的 MessageSegment 显示

### 🐛 Bug 修复

- 修复上版本会在发送时删除 `File` 的问题

## [0.1.0-beta.7] - 2023-02-09

### 🚀 新功能

- 使用 NoneBot2 自带的 logger_wrapper

### 🐛 Bug 修复

- 修复上版本的 JSON 序列化错误

## [0.1.0-beta.6] - 2023-02-07

### 🚀 新功能

- 适配 Telegram Bot API 6.5
- 将 `reply_to_message` `pinned_message` 解析为 `MessageEvent`
- 使用真正的 Long Polling 获取事件

### 🐛 Bug 修复

- 为指定的 Method 而非全部 Method 检测文件

## [0.1.0-beta.5] - 2023-01-14

### 🚀 新功能

- 自动解析 call_api 的返回值，并支持位置参数
- 新增 `PRIVATE` `GROUP` 等 Permission
- 部分 MessageSegment 增加 `has_spoiler` 字段
- 新增 `InlineEvent` `PollEvent` `PollAnswerEvent` 等 Event

### 🐛 Bug 修复

- 修复许多错误字段
- 不再将所有 Excetion 视为 `NetworkException` 处理
- 修复部分 MessageSegment 的 data 错误

### 📝 文档

- 添加下载文件的示例

## [0.1.0-beta.4] - 2022-12-31

### 🚀 新功能

- 适配 Telegram Bot API 6.3
- 适配 Telegram Bot API 6.4
- 新增 `ForumTopicMessageEvent` `ForumTopicEditedMessageEvent`

### 📝 文档

- 更新使用指南

## [0.1.0-beta.3] - 2022-09-16

### 🚀 新功能

- 新增 `ChatJoinRequestEvent` [@lgc2333](https://github.com/lgc2333) ([#10](https://github.com/nonebot/adapter-telegram/pull/10))
- 适配 Telegram Bot API 6.1
- 适配 Telegram Bot API 6.2

### 🐛 Bug 修复

- 修复 `Audio` 的错误字段 [@lgc2333](https://github.com/lgc2333) ([#9](https://github.com/nonebot/adapter-telegram/pull/9))

### 📝 文档

- 添加回复消息和 Inline Mode 的示例

## [0.1.0-beta.2] - 2022-05-28

### 🚀 新功能

- photo 消息段的 file_id 现在指向分辨率最高的图片
- DEBUG 模式下打印较完整的事件描述
- 适配 Telegram Bot API 6.0

### 🐛 Bug 修复

- 修复带有 `<tag>` 的消息无法打印日志的问题

## [0.1.0-beta.1] - 2022-03-15

### 🚀 新功能

- 适配 NoneBot2 2.0.0b2
- 适配 Telegram Bot API 5.7
- 提供 telegram_model 字段
- 使用类似 OneBot 的消息段
- 缩短事件在日志中的描述

### 🐛 Bug 修复

- 修复 Bot 方法中的可选参数
- 修复 MessageSegment 中的 bytes 类型注解
- 修复使用 bytes 无法发送文件的问题
- 修复 pydantic Model 的 JSON 序列化
- 修复 Model 中的可选字段

### 📝 文档

- 添加发送图片的示例

## [0.1.0-beta] - 2022-01-01

### 🚀 新功能

- 适配 NoneBot2 2.0.0b1
- 支持多个机器人同时在线

[Unreleased]: https://github.com/nonebot/adapter-telegram/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/nonebot/adapter-telegram/compare/v0.1.0b21...v0.1.0
[0.1.0-beta.16]: https://github.com/nonebot/adapter-telegram/compare/v0.1.0b15...v0.1.0b16
[0.1.0-beta.15]: https://github.com/nonebot/adapter-telegram/compare/v0.1.0b14...v0.1.0b15
[0.1.0-beta.14]: https://github.com/nonebot/adapter-telegram/compare/v0.1.0b13...v0.1.0b14
[0.1.0-beta.13]: https://github.com/nonebot/adapter-telegram/compare/v0.1.0b12...v0.1.0b13
[0.1.0-beta.12]: https://github.com/nonebot/adapter-telegram/compare/v0.1.0b11...v0.1.0b12
[0.1.0-beta.11]: https://github.com/nonebot/adapter-telegram/compare/v0.1.0b10...v0.1.0b11
[0.1.0-beta.10]: https://github.com/nonebot/adapter-telegram/compare/v0.1.0b9...v0.1.0b10
[0.1.0-beta.9]: https://github.com/nonebot/adapter-telegram/compare/v0.1.0b8...v0.1.09b
[0.1.0-beta.8]: https://github.com/nonebot/adapter-telegram/compare/v0.1.0b7...v0.1.0b8
[0.1.0-beta.7]: https://github.com/nonebot/adapter-telegram/compare/v0.1.0b6...v0.1.0b7
[0.1.0-beta.6]: https://github.com/nonebot/adapter-telegram/compare/v0.1.0b5...v0.1.0b6
[0.1.0-beta.5]: https://github.com/nonebot/adapter-telegram/compare/v0.1.0b4...v0.1.0b5
[0.1.0-beta.4]: https://github.com/nonebot/adapter-telegram/compare/v0.1.0b3...v0.1.0b4
[0.1.0-beta.3]: https://github.com/nonebot/adapter-telegram/compare/v0.1.0b2...v0.1.0b3
[0.1.0-beta.2]: https://github.com/nonebot/adapter-telegram/compare/v0.1.0b1...v0.1.0b2
[0.1.0-beta.1]: https://github.com/nonebot/adapter-telegram/compare/v0.1.0b0...v0.1.0b1
[0.1.0-beta]: https://github.com/nonebot/adapter-telegram/releases/tag/v0.1.0b0
