from typing_extensions import override

from pydantic import validate_call

from .. import model
from .segment import MessageSegment
from ..exception import ApiNotAvailable

FileSource = str | model.InputFile


class Media(MessageSegment):
    __match_args__: tuple[str, ...] = ("file",)

    def __init__(self, file: FileSource):
        self.file = file

    @override
    def send_params(self) -> dict[str, object]:
        params = super().send_params()
        params[self.type] = params.pop("file")
        return params


class Photo(Media):
    type = "photo"

    @validate_call
    def __init__(
        self,
        file: FileSource,
        *,
        has_spoiler: bool | None = None,
        show_caption_above_media: bool | None = None,
    ):
        super().__init__(file)
        self.has_spoiler = has_spoiler
        self.show_caption_above_media = show_caption_above_media

    def to_input_media(self) -> model.InputMediaPhoto:
        return model.InputMediaPhoto(
            media=self.file,
            has_spoiler=self.has_spoiler,
            show_caption_above_media=self.show_caption_above_media,
        )


class LivePhoto(Media):
    type = "live_photo"

    @validate_call
    def __init__(
        self,
        file: FileSource,
        photo: FileSource | None,
        *,
        has_spoiler: bool | None = None,
        show_caption_above_media: bool | None = None,
    ):
        super().__init__(file)
        self.photo = photo
        self.has_spoiler = has_spoiler
        self.show_caption_above_media = show_caption_above_media

    @override
    def send_params(self) -> dict[str, object]:
        if self.photo is None:
            raise ApiNotAvailable
        return super().send_params()

    def to_input_media(self) -> model.InputMediaLivePhoto:
        if self.photo is None:
            raise ApiNotAvailable
        return model.InputMediaLivePhoto(
            media=self.file,
            photo=self.photo,
            has_spoiler=self.has_spoiler,
            show_caption_above_media=self.show_caption_above_media,
        )


class Video(Media):
    type = "video"

    @validate_call
    def __init__(
        self,
        file: FileSource,
        *,
        thumbnail: FileSource | None = None,
        cover: FileSource | None = None,
        start_timestamp: int | None = None,
        has_spoiler: bool | None = None,
        show_caption_above_media: bool | None = None,
        supports_streaming: bool | None = None,
        width: int | None = None,
        height: int | None = None,
        duration: int | None = None,
    ):
        super().__init__(file)
        self.thumbnail = thumbnail
        self.cover = cover
        self.start_timestamp = start_timestamp
        self.has_spoiler = has_spoiler
        self.show_caption_above_media = show_caption_above_media
        self.supports_streaming = supports_streaming
        self.width = width
        self.height = height
        self.duration = duration

    def to_input_media(self) -> model.InputMediaVideo:
        return model.InputMediaVideo(
            media=self.file,
            thumbnail=self.thumbnail,
            cover=self.cover,
            start_timestamp=self.start_timestamp,
            has_spoiler=self.has_spoiler,
            show_caption_above_media=self.show_caption_above_media,
            supports_streaming=self.supports_streaming,
            width=self.width,
            height=self.height,
            duration=self.duration,
        )


class Animation(Media):
    type = "animation"

    @validate_call
    def __init__(
        self,
        file: FileSource,
        *,
        thumbnail: FileSource | None = None,
        has_spoiler: bool | None = None,
        show_caption_above_media: bool | None = None,
        width: int | None = None,
        height: int | None = None,
        duration: int | None = None,
    ):
        super().__init__(file)
        self.thumbnail = thumbnail
        self.has_spoiler = has_spoiler
        self.show_caption_above_media = show_caption_above_media
        self.width = width
        self.height = height
        self.duration = duration


class Audio(Media):
    type = "audio"

    @validate_call
    def __init__(
        self,
        file: FileSource,
        *,
        thumbnail: FileSource | None = None,
        duration: int | None = None,
        performer: str | None = None,
        title: str | None = None,
    ):
        super().__init__(file)
        self.thumbnail = thumbnail
        self.duration = duration
        self.performer = performer
        self.title = title

    def to_input_media(self) -> model.InputMediaAudio:
        return model.InputMediaAudio(
            media=self.file,
            thumbnail=self.thumbnail,
            duration=self.duration,
            performer=self.performer,
            title=self.title,
        )


class Document(Media):
    type = "document"

    @validate_call
    def __init__(
        self,
        file: FileSource,
        *,
        thumbnail: FileSource | None = None,
        disable_content_type_detection: bool | None = None,
    ):
        super().__init__(file)
        self.thumbnail = thumbnail
        self.disable_content_type_detection = disable_content_type_detection

    def to_input_media(self) -> model.InputMediaDocument:
        return model.InputMediaDocument(
            media=self.file,
            thumbnail=self.thumbnail,
            disable_content_type_detection=self.disable_content_type_detection,
        )


class Voice(Media):
    type = "voice"

    @validate_call
    def __init__(self, file: FileSource, *, duration: int | None = None):
        super().__init__(file)
        self.duration = duration


class Sticker(Media):
    type = "sticker"

    @validate_call
    def __init__(self, file: FileSource, *, emoji: str | None = None):
        super().__init__(file)
        self.emoji = emoji


class VideoNote(Media):
    type = "video_note"

    @validate_call
    def __init__(
        self,
        file: FileSource,
        *,
        thumbnail: FileSource | None = None,
        duration: int | None = None,
        length: int | None = None,
    ):
        super().__init__(file)
        self.thumbnail = thumbnail
        self.duration = duration
        self.length = length


AlbumMedia = Photo | Video | Audio | Document | LivePhoto
