import json
from collections.abc import Iterator
from sqlalchemy import select
from app.models.chunks import Chunk
from app.models.document import Document
import ollama
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.database import SessionLocal
from app.models.conversation import Conversation
from app.services import conversation_service as conv_svc

NOT_FOUND_ANSWER = "I couldn't find this information in your documents."

SYSTEM_PROMPT = (
    "You answer questions using only the context provided. "
    "If the answer is not in the context, reply exactly: "
    f'"{NOT_FOUND_ANSWER}" '
    "Be concise. Do not mention the word 'context'."
)


def sse(event: str, data: dict | list) -> str:
    return f"event: {event}\ndata: {json.dumps(data)}\n\n"

def embed_question(text: str) -> list[float]:
    from app.services.ai.embedding_service import embed_question_chunks

    return embed_question_chunks(text)


def search_with_distance(
    db: Session, workspace_id: int, question: str, top_k: int = 5
) -> list[dict]:
    """Nearest chunks of this workspace's READY documents, best first, with distance."""
    vector = embed_question(question)
    distance = Chunk.embedding.cosine_distance(vector).label("distance")
    stmt = (
        select(Chunk, Document.filename, distance)
        .join(Document, Document.id == Chunk.document_id)
        .where(Chunk.workspace_id == workspace_id, Document.status == "ready")
        .order_by(distance)
        .limit(top_k)
    )
    return [
        {
            "document_id": chunk.document_id,
            "filename": filename,
            "page": chunk.page,
            "text": chunk.text,
            "distance": float(dist),
        }
        for chunk, filename, dist in db.execute(stmt).all()
    ]


def retrieve(db: Session, workspace_id: int, question: str, top_k: int = 5) -> list[dict]:
    rows = search_with_distance(db, workspace_id, question, top_k)
    return [r for r in rows if r["distance"] <= settings.max_chunk_distance]


def build_messages(history: list[dict], chunks: list[dict], question: str) -> list[dict]:
    context = "\n\n".join(
        f"[{c['filename']}, page {c['page']}]\n{c['text']}" for c in chunks
    )
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    messages += history
    messages.append(
        {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"}
    )
    return messages


def stream_llm(messages: list[dict]) -> Iterator[str]:
    stream = ollama.chat(model=settings.llm_model, messages=messages, stream=True)  # adapt setting name
    for part in stream:
        token = part["message"]["content"]
        if token:
            yield token


SNIPPET_LENGTH = 200


def make_snippet(text: str) -> str:
    clean = " ".join(text.split())            
    if len(clean) <= SNIPPET_LENGTH:
        return clean
    return clean[:SNIPPET_LENGTH].rstrip() + "..."


def unique_sources(chunks: list[dict]) -> list[dict]:
    """One source per (document, page). Chunks arrive best match first, so keep the first."""
    seen, sources = set(), []
    for c in chunks:
        key = (c["document_id"], c["page"])
        if key in seen:
            continue
        seen.add(key)
        sources.append(
            {
                "document_id": c["document_id"],
                "filename": c["filename"],
                "page": c["page"],
                "snippet": make_snippet(c["text"]),
            }
        )
    return sources


def _save_assistant_message(conversation_id: int, text: str, sources: list[dict] | None):
    db = SessionLocal()
    try:
        conversation = db.get(Conversation, conversation_id)
        if conversation is not None:
            conv_svc.add_message(db, conversation, "assistant", text, sources)
    finally:
        db.close()


def answer_events(
    conversation_id: int, question: str, history: list[dict], chunks: list[dict]
) -> Iterator[str]:
    yield sse("meta", {"conversation_id": conversation_id})

    parts: list[str] = []
    sources: list[dict] | None = None
    try:
        if not chunks:
            parts.append(NOT_FOUND_ANSWER)
            yield sse("token", {"text": NOT_FOUND_ANSWER})
            sources = []
        else:
            for token in stream_llm(build_messages(history, chunks, question)):
                parts.append(token)
                yield sse("token", {"text": token})
            if "".join(parts).strip() == NOT_FOUND_ANSWER:
                sources = []
            else:
                sources = unique_sources(chunks)
        yield sse("sources", sources)
        yield sse("done", {})
    except Exception:
        yield sse("error", {"detail": "Something went wrong while answering."})
    finally:
        text = "".join(parts).strip()
        if text:
            _save_assistant_message(conversation_id, text, sources)