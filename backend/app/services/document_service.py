from datetime import datetime, timedelta, timezone

from fastapi import UploadFile, HTTPException
from sqlalchemy import delete, func, select
from sqlalchemy.orm import Session

from app.core.config import settings
from app.models.chunks import Chunk
from app.models.document import Document, DocumentStatus
from app.services import storage_service

MAX_BYTES = settings.max_upload_mb * 1024 * 1024

S = DocumentStatus

ALLOWED_TRANSITIONS = {
    S.QUEUED.value: {S.PROCESSING.value, S.FAILED.value},
    S.PROCESSING.value: {S.READY.value, S.FAILED.value},
    S.FAILED.value: {S.QUEUED.value},
    S.READY.value: set(),
}


class UploadError(Exception):
    def __init__(self, status_code: int, message: str):
        self.status_code = status_code
        self.message = message
        super().__init__(message)


class InvalidStatusTransition(Exception):
    pass


class DocumentBusyError(Exception):
    pass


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
    except Exception:
        raise UploadError(500, "Could not save the file")
    except UploadError as e:
        raise HTTPException(status_code=e.status_code, detail=e.message)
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
            status=DocumentStatus.QUEUED.value,
        )
        db.add(document)
        db.commit()
        db.refresh(document)
        return document
    except Exception:
        db.rollback()
        storage_service.delete_file(relative_path)
        raise


def list_documents_service(
    db: Session,
    workspace_id: int,
    limit: int = 20,
    offset: int = 0,
    status: DocumentStatus | None = None,
):
    conditions = [Document.workspace_id == workspace_id]
    if status is not None:
        conditions.append(Document.status == status.value)

    total = db.execute(
        select(func.count()).select_from(Document).where(*conditions)
    ).scalar_one()

    items = (
        db.execute(
            select(Document)
            .where(*conditions)
            .order_by(Document.created_at.desc(), Document.id.desc())
            .limit(limit)
            .offset(offset)
        )
        .scalars()
        .all()
    )
    return items, total


def get_document_in_workspace(db: Session, document_id: int, workspace_id: int):
    query = select(Document).where(
        Document.id == document_id,
        Document.workspace_id == workspace_id,
    )
    return db.execute(query).scalar_one_or_none()


def set_status(
    db: Session,
    document: Document,
    new_status: DocumentStatus,
    error: str | None = None,
) -> Document:
    """The only place that changes a document's status."""
    if new_status.value not in ALLOWED_TRANSITIONS.get(document.status, set()):
        raise InvalidStatusTransition(f"{document.status} -> {new_status.value}")

    document.status = new_status.value
    if new_status == S.FAILED:
        document.error_message = (error or "Processing failed")[:500]
    else:
        document.error_message = None
    if new_status == S.PROCESSING:
        document.processing_started_at = datetime.now(timezone.utc)

    db.commit()
    db.refresh(document)
    return document


def retry_document(db: Session, document: Document) -> Document:
    return set_status(db, document, S.QUEUED)


def fail_stuck_documents(db: Session, minutes: int = 15) -> int:
    cutoff = datetime.now(timezone.utc) - timedelta(minutes=minutes)
    stuck = db.execute(
        select(Document).where(
            Document.status == S.PROCESSING.value,
            Document.processing_started_at < cutoff,
        )
    ).scalars().all()
    for doc in stuck:
        set_status(db, doc, S.FAILED, "Processing took too long")
    return len(stuck)


def delete_document(db: Session, document: Document) -> None:
    if document.status == DocumentStatus.PROCESSING.value:
        raise DocumentBusyError()

    file_path = document.file_path

    db.execute(delete(Chunk).where(Chunk.document_id == document.id))
    db.delete(document)
    db.commit()

    storage_service.delete_file(file_path)