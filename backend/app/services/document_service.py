from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.document import Document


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