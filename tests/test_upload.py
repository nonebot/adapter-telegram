import json
from pathlib import Path

import pytest

import nonebot
from nonebot.drivers import Request, Response
from nonebot.adapters.telegram import Bot, Adapter
from nonebot.adapters.telegram.model import InputMediaVideo, InputRichMessage
from nonebot.adapters.telegram.config import BotConfig
from nonebot.adapters.telegram.upload import Uploads


@pytest.fixture
def uploads(monkeypatch: pytest.MonkeyPatch):
    requests: list[Request] = []

    async def capture(request: Request):
        requests.append(request)
        return Response(200, content=b'{"ok":true,"result":true}', request=request)

    adapter = Adapter(nonebot.get_driver())
    monkeypatch.setattr(adapter, "request", capture)
    bot = Bot(adapter, "123", config=BotConfig(token="123:test"))

    async def send(api: str, **params) -> Request:
        await adapter._call_api(bot, api, **params)
        return requests[-1]

    return send


async def test_webhook_certificate(uploads):
    params = {
        "url": "https://example.org",
        "allowed_updates": ["message", "callback_query"],
        "drop_pending_updates": False,
    }
    request = await uploads("set_webhook", **params)
    assert request.json["drop_pending_updates"] is False
    assert request.json["allowed_updates"] == ["message", "callback_query"]

    request = await uploads(
        "set_webhook", **params, certificate=("public.pem", b"cert")
    )
    assert request.json is None
    assert request.data["url"] == "https://example.org"
    assert json.loads(request.data["allowed_updates"]) == ["message", "callback_query"]
    assert request.data["drop_pending_updates"] == "false"
    assert "certificate" not in request.data
    assert request.files == [("certificate", ("public.pem", b"cert", None))]


async def test_direct_files_and_paths(uploads, tmp_path: Path):
    path = tmp_path / "image.jpg"
    path.write_bytes(b"image")
    request = await uploads(
        "send_video_note", chat_id=1, video_note=b"video", thumbnail=path
    )
    assert request.data == {"chat_id": "1"}
    files = dict(request.files)
    assert files["video_note"][1] == b"video"
    assert files["thumbnail"] == ("image.jpg", b"image", None)

    request = await uploads("send_photo", photo=str(path))
    assert request.files is None
    assert request.json == {"photo": str(path)}

    request = await uploads("delete_sticker_from_set", sticker=str(path))
    assert request.files is None
    assert request.json == {"sticker": str(path)}


def test_input_file_serialization_is_scoped_to_the_request():
    path = Path("clip.mp4")
    video = InputMediaVideo(
        media=path, thumbnail=("cover.jpg", b"\xff"), cover=str(path)
    )
    files = Uploads()
    encoded = video.model_dump(mode="json", context=files, exclude_none=True)
    assert encoded["cover"] == str(path)
    assert len(files) == 2
    plain = video.model_dump()
    for key, file in (("media", path), ("thumbnail", ("cover.jpg", b"\xff"))):
        assert encoded[key].startswith("attach://")
        assert files[encoded[key].removeprefix("attach://")] == file
        assert plain[key] == file


async def test_nested_path_and_remote_id_are_distinct(uploads, tmp_path: Path):
    path = tmp_path / "clip.mp4"
    path.write_bytes(b"clip")
    video = InputMediaVideo(media=path, cover=str(path))
    request = await uploads("edit_message_media", media=video)
    media = json.loads(request.data["media"])
    assert media["cover"] == str(path)
    assert request.files == [
        (media["media"].removeprefix("attach://"), ("clip.mp4", b"clip", None))
    ]
    assert video.media == path


async def test_reusable_media_with_duplicate_filenames(uploads, tmp_path: Path):
    path = tmp_path / "caption.txt"
    path.write_text("private")
    video = InputMediaVideo(
        media=("same.mp4", b"video"), thumbnail=b"image", caption=str(path)
    )
    photo = {"type": "photo", "media": ("same.mp4", b"other"), "caption": None}
    for _ in range(2):
        request = await uploads("send_media_group", chat_id=1, media=[video, photo])
        first, second = json.loads(request.data["media"])
        assert first["caption"] == str(path)
        assert first["type"] == "video"
        assert "caption" not in second
        files = dict(request.files)
        assert len(files) == 3
        for ref, content in (
            (first["media"], b"video"),
            (first["thumbnail"], b"image"),
            (second["media"], b"other"),
        ):
            assert ref.startswith("attach://")
            assert files[ref.removeprefix("attach://")][1] == content
    assert video.media == ("same.mp4", b"video")
    assert video.thumbnail == b"image"
    assert photo["media"] == ("same.mp4", b"other")


async def test_remote_media_stays_json(uploads):
    file_id = "A" * 300
    url = "https://example.org/thumbnail.jpg"
    video = InputMediaVideo(media=file_id, thumbnail=url)
    request = await uploads("edit_message_media", media=video)
    assert request.files is None
    assert request.data is None
    assert request.json["media"] == {
        "type": "video",
        "media": file_id,
        "thumbnail": url,
    }


@pytest.mark.parametrize("as_model", [True, False])
async def test_nested_rich_message(uploads, as_model):
    rich_message = {
        "blocks": [
            {
                "type": "expandable_blockquote",
                "blocks": [
                    {
                        "type": "video",
                        "video": {
                            "type": "video",
                            "media": "file-id",
                            "cover": ("cover.jpg", b"\xff\xd8"),
                        },
                    }
                ],
            }
        ]
    }
    if as_model:
        rich_message = InputRichMessage.model_validate(rich_message)
    request = await uploads("send_rich_message", rich_message=rich_message)
    blocks = json.loads(request.data["rich_message"])["blocks"]
    video = blocks[0]["blocks"][0]["video"]
    assert video["media"] == "file-id"
    assert video["cover"].startswith("attach://")
    assert request.files == [
        (video["cover"].removeprefix("attach://"), ("cover.jpg", b"\xff\xd8", None))
    ]
