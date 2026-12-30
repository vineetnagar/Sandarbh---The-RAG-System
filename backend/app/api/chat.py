from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_owned_workspace
from app.core.database import get_db
from app.schemas.chat import ChatRequest
from app.services import chat_service
from app.services import conversation_service as conv_svc

router = APIRouter(prefix="/workspaces/{workspace_id}/chat", tags=["chat"])


@router.post("")
def chat_route(
    body: ChatRequest,
    workspace=Depends(get_owned_workspace),
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if body.conversation_id is None:
        conversation = conv_svc.create_conversation(
            db, current_user.id, workspace.id, title=body.question[:50]
        )
    else:
        conversation = conv_svc.get_conversation_for_user(
            db, body.conversation_id, current_user.id, workspace.id
        )
        if conversation is None:
            raise HTTPException(status_code=404, detail="Conversation not found")

    history = [
        {"role": m.role, "content": m.content}
        for m in conv_svc.recent_messages(db, conversation.id, limit=6)
    ]
    conv_svc.add_message(db, conversation, "user", body.question)

    chunks = chat_service.retrieve(db, workspace.id, body.question)

    return StreamingResponse(
        chat_service.answer_events(conversation.id, body.question, history, chunks),
        media_type="text/event-stream",
        headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
    )