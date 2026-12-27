from sqlalchemy import select
from sqlalchemy.orm import Session
from fastapi import status, UploadFile, File
from app.models.document import Document
import uuid
from pathlib import Path
from app.core.config import Settings
from app.models.document import Document


CHUNK_SIZE= 1024 * 1024
MAX_BYTES = Settings.max_upload_mb * CHUNK_SIZE

class UploadError(Exception):
    def __init__(self, status_code: str, message: str):
        self.status_code = status_code
        self.message = message
        super().__init__(message)


def delete_quitely(path: Path) ->None:
    try:
        path.unlink(missing_ok=True)
    except OSError:
        pass

def save_upload(db: Session, workspace_id: int, upload_file: UploadFile=File) -> Document:
    original_name = upload_file.filename or ""

    if not original_name.lower().endswith(".pdf"):
        raise UploadError(415, "Only PDF files are allowed")

    header = upload_file.file.read(5)

    if header != b"%PDF-":
        raise UploadError(415, "File is not valid PDF")

    folder = Path(Settings.upload_dir) / str(workspace_id)
    folder.mkdir(parent=True, exist_ok=True)
    file_path = folder / f"{uuid.uuid4().hex}.pdf"

    total = 0
    try:
        with open(file_path, "wb")as out:
            while True:
                chunk = upload_file.file.read(CHUNK_SIZE)
                if not chunk:
                    break
                total += len(chunk)
                if total > MAX_BYTES:
                    raise UploadError(413, f"File too large(max {Settings.max_upload_mb} MB)")
                out.write(chunk)
    except OSError:
        _delete_quietly(file_path)
        raise UploadError(500, "Could not save the file")

    if total == 0:
        _delete_quietly(file_path)
        raise UploadError(400, "File is empty")

    try: 
        document = Document(
            workspace_id = workspace_id
            filename = original_name
            file_path = str(file_path)
            status = "queued"
        )
        db.add(document)
        db.commit()
        db.refresh(document)
        return document
    except Exception:
        db.rollback()
        _delete_quietly(file_path)
        raise



def list_documents_service(db: Session, workspace_id: int):
    query = (
        select(Document)
        .where(Document.workspace_id == workspace_id)
        .order_by(Document.created_at.desc())
    )
    return db.execute(query).scalars().all()


def get_document_in_workspace(db: Session, document_id: int, workspace_id: int):
    query = select(Document).where(
        Document.id == document_id,
        Document.workspace_id == workspace_id,
    )
    return db.execute(query).scalar_one_or_none()

