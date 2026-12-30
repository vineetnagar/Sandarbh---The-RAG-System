from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.conversation import Conversation
from app.models.message import Message

DEFAULT_TITLE = "New chat"


def create_conversation(
    db: Session, user_id: int, workspace_id: int, title: str | None = None
) -> Conversation:
    conversation = Conversation(
        user_id=user_id,
        workspace_id=workspace_id,
        title=(title or DEFAULT_TITLE).strip()[:200] or DEFAULT_TITLE,
    )
    db.add(conversation)
    db.commit()
    db.refresh(conversation)
    return conversation


def list_conversations(
    db: Session, user_id: int, workspace_id: int, limit: int = 20, offset: int = 0
) -> tuple[list[Conversation], int]:
    base = select(Conversation).where(
        Conversation.user_id == user_id,
        Conversation.workspace_id == workspace_id,
    )
    total = db.scalar(select(func.count()).select_from(base.subquery()))
    items = db.scalars(
        base.order_by(Conversation.updated_at.desc(), Conversation.id.desc())
        .limit(limit)
        .offset(offset)
    ).all()
    return list(items), total or 0


def get_conversation_for_user(
    db: Session, conversation_id: int, user_id: int, workspace_id: int
) -> Conversation | None:
    """Returns None if it doesn't exist OR belongs to someone else."""
    return db.scalar(
        select(Conversation).where(
            Conversation.id == conversation_id,
            Conversation.user_id == user_id,
            Conversation.workspace_id == workspace_id,
        )
    )


def add_message(
    db: Session,
    conversation: Conversation,
    role: str,
    content: str,
    sources: list[dict] | None = None,
) -> Message:
    if role not in ("user", "assistant"):
        raise ValueError("role must be 'user' or 'assistant'")

    message = Message(
        conversation_id=conversation.id,
        role=role,
        content=content,
        sources=sources,
    )
    db.add(message)
    conversation.updated_at = func.now()      # moves this chat to the top of the list
    db.commit()
    db.refresh(message)
    return message


def list_messages(db: Session, conversation_id: int) -> list[Message]:
    return list(
        db.scalars(
            select(Message)
            .where(Message.conversation_id == conversation_id)
            .order_by(Message.id)
        ).all()
    )


def recent_messages(db: Session, conversation_id: int, limit: int = 6) -> list[Message]:
    """The last N messages in chronological order (used later for follow-up questions)."""
    rows = db.scalars(
        select(Message)
        .where(Message.conversation_id == conversation_id)
        .order_by(Message.id.desc())
        .limit(limit)
    ).all()
    return list(reversed(rows))


def delete_conversation(db: Session, conversation: Conversation) -> None:
    db.delete(conversation)       # its messages are deleted too (cascade)
    db.commit()