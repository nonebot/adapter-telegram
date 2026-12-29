from uuid import uuid4
from typing import Any, cast
from functools import partial
from typing_extensions import override

from pydantic import TypeAdapter

from nonebot.message import handle_event
from nonebot.adapters import Bot as BaseBot
from nonebot.adapters import Adapter

from .api import API
from .event import Event, MessageEvent, EventWithChat, GuestMessageEvent
from .model import (
    InputMedia,
    ReplyParameters,
    InputTextMessageContent,
    InlineQueryResultArticle,
)
from .config import BotConfig
from .message import File, Entity, Message, UnCombinFile, MessageSegment
from .exception import ApiNotAvailable


class Bot(BaseBot, API):
    """
    Telegram Bot 适配。继承属性参考 `BaseBot <./#class-basebot>`_ 。
    """

    def __init__(
        self,
        adapter: "Adapter",
        self_id: str,
        *,
        config: BotConfig | None = None,
    ):
        if not config:
            raise ValueError("config is required")

        super().__init__(adapter, self_id)
        self.username: str | None = None
        self.active_usernames: set[str] = set()
        self.bot_config = config
        self.secret_token = uuid4().hex

    @staticmethod
    def get_bot_id_by_token(token: str) -> str:
        return token.split(":")[0]

    def _check_tome(self, event: MessageEvent):
        def process_first_segment(message: Message):
            if not message:
                message.append(Entity.text(""))
            elif message[0].is_text():
                message[0].data["text"] = message[0].data["text"].lstrip()
                if not str(message[0]):
                    del message[0]
                    process_first_segment(message)

        def addressed_to_me(username: str) -> bool:
            name = username.lower()
            return name in self.active_usernames or (
                self.username is not None and name == self.username.lower()
            )

        if not event.message:
            return
        segment = event.message[0]
        if segment.type == "bot_command":
            command, _, username = str(segment).partition("@")
            if username and addressed_to_me(username):
                event.message[0] = Entity.bot_command(command)
                event._tome = True
                return

        if (
            event.reply_to_message
            and event.reply_to_message.from_
            and str(event.reply_to_message.from_.id) == self.self_id
        ):
            event._tome = True
            return

        if segment.type == "mention":
            if addressed_to_me(str(segment)[1:]):
                del event.message[0]
                process_first_segment(event.message)
                event._tome = True
        elif segment.type == "text":
            text = str(segment)
            for nickname in self.config.nickname:
                if nickname in text:
                    event.message[0].data["text"] = text.replace(nickname, "", 1)
                    process_first_segment(event.message)
                    event._tome = True
                    break

    async def handle_event(self, event: Event):
        if isinstance(event, MessageEvent):
            self._check_tome(event)
        await handle_event(self, event)

    @override
    async def call_api(self, api: str, **data: Any) -> Any:
        result = await super().call_api(api, **data)
        method = getattr(API, api, None)
        if method is None:
            return result
        return TypeAdapter(method.__annotations__["return"]).validate_python(result)

    def __getattribute__(self, __name: str, /) -> Any:
        if not __name.startswith("__") and hasattr(API, __name):
            return partial(self.call_api, __name)
        return object.__getattribute__(self, __name)

    async def send_to(
        self,
        chat_id: int | str,
        message: str | Message | MessageSegment,
        *,
        message_thread_id: int | None = None,
        media_group_caption_index: int = 0,
        **kwargs,
    ):
        """发送消息，将文本段作为媒体的说明文字。"""
        if message_thread_id is not None:
            kwargs["message_thread_id"] = message_thread_id
        if isinstance(message, str):
            return await self.send_message(chat_id=chat_id, text=message, **kwargs)

        segments = [message] if isinstance(message, MessageSegment) else message
        entities: list[Entity] = []
        media: list[MessageSegment] = []
        for segment in segments:
            if segment.type == "reply":
                if "reply_parameters" in kwargs:
                    raise ApiNotAvailable
                kwargs["reply_parameters"] = ReplyParameters(**segment.data)
            elif isinstance(segment, Entity):
                entities.append(segment)
            else:
                media.append(segment)

        text = "".join(map(str, entities))
        formatted = Entity.build_telegram_entities(entities)
        if not media:
            if formatted:
                kwargs["entities"] = formatted
            return await self.send_message(chat_id=chat_id, text=text, **kwargs)

        if len(media) == 1:
            segment = media[0]
            data = {k: v for k, v in segment.data.items() if v is not None}
            if isinstance(segment, File):
                data[segment.type] = data.pop("file")
            if entities:
                if isinstance(segment, UnCombinFile) or (
                    not isinstance(segment, File)
                    and segment.type not in {"paid_media", "widget", "shared_widget"}
                ):
                    raise ApiNotAvailable
                data["caption"] = text
                if formatted:
                    data["caption_entities"] = formatted
            return await self.call_api(
                f"send_{segment.type}", chat_id=chat_id, **(data | kwargs)
            )

        album = []
        media_adapter = TypeAdapter(InputMedia)
        for segment in media:
            if (
                not isinstance(segment, File)
                or isinstance(segment, UnCombinFile)
                or segment.type in {"animation", "voice"}
            ):
                raise ApiNotAvailable
            data = segment.data.copy()
            data["media"] = data.pop("file")
            album.append(media_adapter.validate_python({"type": segment.type, **data}))
        if entities:
            try:
                target = album[media_group_caption_index]
            except IndexError:
                target = album[0]
            target.caption = text
            target.caption_entities = formatted
        return await self.send_media_group(chat_id=chat_id, media=album, **kwargs)

    @override
    async def send(
        self,
        event: Event,
        message: str | Message | MessageSegment,
        disable_notification: bool | None = None,
        protect_content: bool | None = None,
        **kwargs,
    ) -> Any:
        if isinstance(event, GuestMessageEvent):
            if not event.guest_query_id:
                raise ApiNotAvailable
            segments = Message(message)
            if not all(isinstance(segment, Entity) for segment in segments):
                raise ApiNotAvailable
            text = str(segments)
            if formatted := Entity.build_telegram_entities(
                cast(Message[Entity], segments)
            ):
                kwargs["entities"] = formatted
            result = InlineQueryResultArticle(
                id=uuid4().hex,
                title=text,
                reply_markup=kwargs.pop("reply_markup", None),
                input_message_content=InputTextMessageContent(
                    message_text=text, **kwargs
                ),
            )
            return await self.answer_guest_query(
                guest_query_id=event.guest_query_id, result=result
            )

        if not isinstance(event, EventWithChat) or event.chat is None:
            raise ApiNotAvailable
        if connection := getattr(event, "business_connection_id", None):
            kwargs.setdefault("business_connection_id", connection)
        if topic := getattr(event, "direct_messages_topic", None):
            kwargs.setdefault("direct_messages_topic_id", topic.topic_id)
        elif event.chat.type == "private" or getattr(event, "is_topic_message", False):
            if (thread := getattr(event, "message_thread_id", None)) is not None:
                kwargs.setdefault("message_thread_id", thread)

        return await self.send_to(
            event.chat.id,
            message,
            disable_notification=disable_notification,
            protect_content=protect_content,
            **kwargs,
        )
