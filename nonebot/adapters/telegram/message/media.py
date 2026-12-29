from typing import Self
from typing_extensions import override

from pydantic import validate_call

from .. import model
from .segment import MessageSegment
from ..exception import ApiNotAvailable

FileSource = str | model.InputFile


def _file_id(photo: model.PhotoSize | None) -> str | None:
    return photo.file_id if photo else None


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

    @classmethod
    def from_telegram(
        cls, photos: list[model.PhotoSize], source: model.Message
    ) -> Self:
        return cls(
            photos[-1].file_id,
            has_spoiler=source.has_media_spoiler,
            show_caption_above_media=source.show_caption_above_media,
        )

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

    @classmethod
    def from_telegram(cls, live: model.LivePhoto, source: model.Message) -> Self:
        photos = live.photo or source.photo
        return cls(
            live.file_id,
            photos[-1].file_id if photos else None,
            has_spoiler=source.has_media_spoiler,
            show_caption_above_media=source.show_caption_above_media,
        )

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

    @classmethod
    def from_telegram(cls, video: model.Video, source: model.Message) -> Self:
        return cls(
            video.file_id,
            thumbnail=_file_id(video.thumbnail),
            cover=video.cover[-1].file_id if video.cover else None,
            start_timestamp=video.start_timestamp,
            width=video.width,
            height=video.height,
            duration=video.duration,
            has_spoiler=source.has_media_spoiler,
            show_caption_above_media=source.show_caption_above_media,
        )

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

    @classmethod
    def from_telegram(cls, animation: model.Animation, source: model.Message) -> Self:
        return cls(
            animation.file_id,
            thumbnail=_file_id(animation.thumbnail),
            width=animation.width,
            height=animation.height,
            duration=animation.duration,
            has_spoiler=source.has_media_spoiler,
            show_caption_above_media=source.show_caption_above_media,
        )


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

    @classmethod
    def from_telegram(cls, audio: model.Audio) -> Self:
        return cls(
            audio.file_id,
            thumbnail=_file_id(audio.thumbnail),
            duration=audio.duration,
            performer=audio.performer,
            title=audio.title,
        )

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

    @classmethod
    def from_telegram(cls, document: model.Document) -> Self:
        return cls(document.file_id, thumbnail=_file_id(document.thumbnail))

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

    @classmethod
    def from_telegram(cls, note: model.VideoNote) -> Self:
        return cls(
            note.file_id,
            thumbnail=_file_id(note.thumbnail),
            duration=note.duration,
            length=note.length,
        )


AlbumMedia = Photo | Video | Audio | Document | LivePhoto
