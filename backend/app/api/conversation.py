from fastapi import APIRouter, Depends, HTTPException, Query, Response, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_owned_workspace
from app.core.database import get_db
from app.schemas.conversation import (
    ConversationCreate,
    ConversationDetail,
    ConversationListResponse,
    ConversationResponse,
)
from app.services import conversation_service as svc

router = APIRouter(
    prefix="/workspaces/{workspace_id}/conversations", tags=["conversations"]
)

NOT_FOUND = "Conversation not found"


@router.post("", response_model=ConversationResponse, status_code=status.HTTP_201_CREATED)
def create_conversation_route(
    body: ConversationCreate,
    workspace=Depends(get_owned_workspace),
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return svc.create_conversation(db, current_user.id, workspace.id, body.title)


@router.get("", response_model=ConversationListResponse)
def list_conversations_route(
    limit: int = Query(20, ge=1, le=100),
    offset: int = Query(0, ge=0),
    workspace=Depends(get_owned_workspace),
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    items, total = svc.list_conversations(
        db, current_user.id, workspace.id, limit=limit, offset=offset
    )
    return ConversationListResponse(items=items, total=total, limit=limit, offset=offset)


@router.get("/{conversation_id}", response_model=ConversationDetail)
def get_conversation_route(
    conversation_id: int,
    workspace=Depends(get_owned_workspace),
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    conversation = svc.get_conversation_for_user(
        db, conversation_id, current_user.id, workspace.id
    )
    if conversation is None:
        raise HTTPException(status_code=404, detail=NOT_FOUND)
    return conversation


@router.delete("/{conversation_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_conversation_route(
    conversation_id: int,
    workspace=Depends(get_owned_workspace),
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    conversation = svc.get_conversation_for_user(
        db, conversation_id, current_user.id, workspace.id
    )
    if conversation is None:
        raise HTTPException(status_code=404, detail=NOT_FOUND)
    svc.delete_conversation(db, conversation)
    return Response(status_code=status.HTTP_204_NO_CONTENT)