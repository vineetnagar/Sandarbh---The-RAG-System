from fastapi import UploadFile
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import settings
from app.models.document import Document
from app.services import storage_service

MAX_BYTES = settings.max_upload_mb * 1024 * 1024


class UploadError(Exception):
    def __init__(self, status_code: int, message: str):
        self.status_code = status_code
        self.message = message
        super().__init__(message)


def save_upload(db: Session, workspace_id: int, upload_file: UploadFile) -> Document:
    original_name = upload_file.filename or ""

    if not original_name.lower().endswith(".pdf"):
        raise UploadError(415, "Only PDF files are allowed")

    if upload_file.file.read(5) != b"%PDF-":
        raise UploadError(415, "File is not a valid PDF")
    upload_file.file.seek(0)

    try:
        relative_path, total = storage_service.save_stream(
            workspace_id, upload_file.file, MAX_BYTES
        )
    except storage_service.FileTooLargeError:
        raise UploadError(413, f"File too large (max {settings.max_upload_mb} MB)")
    except OSError:
        raise UploadError(500, "Could not save the file")

    if total == 0:
        storage_service.delete_file(relative_path)
        raise UploadError(400, "File is empty")

    try:
        document = Document(
            workspace_id=workspace_id,
            filename=original_name,
            file_path=relative_path, 
            status="queued",
        )
        db.add(document)
        db.commit()
        db.refresh(document)
        return document
    except Exception:
        db.rollback()
        storage_service.delete_file(relative_path)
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