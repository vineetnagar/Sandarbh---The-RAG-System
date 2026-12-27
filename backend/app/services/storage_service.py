import shutil
import uuid
from pathlib import Path
from typing import BinaryIO

from app.core.config import Settings

CHUNK_SIZE=1024 * 1024


class FileTooLargeError(Exception):
    pass



def ensure_storage_root() -> None:
    Settings.storage_root.mkdir(parents=True, exist_ok=True)



def resolve_path(relative_path: str) ->Path:
    root=Settings.storage_root
    full=(root / relative_path).resolve()
    if root != full  and root not in full.parents:
        raise ValueError("Path is outside the storage folder")
    return full



def  save_stream(workspace_id: int, stream: BinaryIO, max_bytes: int) -> tuple[str, int]:
    relative=f"{workspace_id} / {uuid.uuid4().hex}.pdf"
    full=resolve_path(relative)
    full.parent.mkdir(parents=True, exist_ok=True)

    total=0
    try:
        with open(full, "wb") as out:
            while True:
                chunk=stream.read(CHUNK_SIZE)
                if not chunk:
                    break
                total += len(chunk)
                if total > max_bytes:
                    raise FileTooLargeError()
                out.write(chunk)
    except Exception:
        delete_file(relative)
        raise
    return relative, total



def delete_file(relative_path: str) -> None:
    try:
        resolve_path(relative_path).unlink(missing_ok=True)
    except (OSError, ValueError):
        pass


def delete_workspace_folder(workspace_id: int) -> None:
    try:
        shutil.rmtree(resolve_path(str(workspace_id)), ignore_errors=True)
    except ValueError:
        pass

