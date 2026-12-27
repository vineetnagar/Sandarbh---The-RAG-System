import logging

from sqlalchemy import delete

from app.core.database import SessionLocal
from app.models.chunks import Chunk
from app.models.document import Document, DocumentStatus
from app.services.ai.chunking_service import chunk_extracted_pages
from app.services.ai.embedding_service import embed_chunks
from app.services.ai.pdf_service import extract_pdf_text
from app.services.document_service import set_status
from app.services.storage_service import resolve_path

logger = logging.getLogger(__name__)

CHUNK_SIZE = 800
OVERLAP = 100


class IngestionError(Exception):
    """An error whose message is safe to show to the user."""


def _mark_failed(db, document_id: int, message: str) -> None:
    db.rollback()
    document = db.get(Document, document_id)
    if document is not None and document.status == DocumentStatus.PROCESSING.value:
        set_status(db, document, DocumentStatus.FAILED, message)


def process_document(document_id: int) -> None:
    db = SessionLocal()
    try:
        document = db.get(Document, document_id)
        if document is None:
            return  
        if document.status != DocumentStatus.QUEUED.value:
            return 

        set_status(db, document, DocumentStatus.PROCESSING)

        try:
            db.execute(delete(Chunk).where(Chunk.document_id == document_id))

            path = resolve_path(document.file_path)
            try:
                pages = extract_pdf_text(str(path))
            except Exception:
                logger.exception("PDF read failed for document %s", document_id)
                raise IngestionError("The PDF could not be read")

            chunks = chunk_extracted_pages(pages, CHUNK_SIZE, OVERLAP)
            if not chunks:
                raise IngestionError("No text could be extracted from this PDF")
            chunks = embed_chunks(chunks)

            for c in chunks:
                db.add(
                    Chunk(
                        document_id=document.id,
                        workspace_id=document.workspace_id,
                        page=c["page"],
                        text=c["chunk"],
                        embedding=c["embedding"],
                    )
                )

            document.page_count = len(pages)
            set_status(db, document, DocumentStatus.READY)  
        except IngestionError as e:
            _mark_failed(db, document_id, str(e))
        except Exception:
            logger.exception("Ingestion failed for document %s", document_id)
            _mark_failed(db, document_id, "Processing failed, please try again")
    finally:
        db.close()