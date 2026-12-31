from typing import Annotated, TypeGuard
from pathlib import Path

import anyio
from pydantic import WrapSerializer, SerializationInfo, SerializerFunctionWrapHandler


class Uploads(dict[str, "InputFile"]):
    """单次请求的 multipart 附件，字段名与文件名相互独立。"""

    def attach(self, file: "InputFile") -> str:
        name = f"upload{len(self)}"
        self[name] = file
        return f"attach://{name}"


def serialize_file(
    value: object, handler: SerializerFunctionWrapHandler, info: SerializationInfo
):
    if isinstance(info.context, Uploads) and is_input_file(value):
        return info.context.attach(value)
    return handler(value)


InputFile = Annotated[bytes | Path | tuple[str, bytes], WrapSerializer(serialize_file)]


def is_input_file(value: object) -> TypeGuard[InputFile]:
    return isinstance(value, bytes | Path) or (
        isinstance(value, tuple)
        and len(value) == 2
        and isinstance(value[0], str)
        and isinstance(value[1], bytes)
    )


async def read_file(name: str, file: InputFile) -> tuple[str, bytes]:
    if isinstance(file, Path):
        return file.name, await anyio.Path(file).read_bytes()
    if isinstance(file, bytes):
        if file.startswith((b"GIF87a", b"GIF89a")):
            name += ".gif"
        return name, file
    return file
