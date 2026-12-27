from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.chunks import Chunk
from app.models.document import Document, DocumentStatus
from app.services.ai.embedding_service import embed_question_chunks


def search_similar_chunks(db: Session, workspace_id: int, question: str, limit: int = 5):
    question_vector = embed_question_chunks(question)
    distance = Chunk.embedding.cosine_distance(question_vector)

    rows = db.execute(
        select(Chunk.text, Chunk.page, Document.filename, distance.label("distance"))
        .join(Document, Document.id == Chunk.document_id)
        .where(
            Chunk.workspace_id == workspace_id,
            Document.status == DocumentStatus.READY.value,
        )        
        .order_by(distance)
        .limit(limit)
    ).all()

    return [
        {
            "text": row.text,
            "page": row.page,
            "filename": row.filename,
            "distance": row.distance,
        }
        for row in rows
    ]