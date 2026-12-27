from fastapi import APIRouter, Depends, HTTPException, Response, status, File, UploadFile
from sqlalchemy.orm import Session
from app.api.deps import get_owned_workspace
from app.api.deps import get_current_user
from app.core.database import get_db
from app.schemas.workspace import Workspace_create, Workspace_response, Workspace_update
from app.schemas.document import DocumentResponse
from app.services.document_service import (
    list_documents_service,
    UploadError,
    list_documents_service,
    save_upload)
from app.services.workspace_service import (
    create_workspace,
    delete_workspace,
    get_workspace_for_user,
    list_workspaces,
    rename_workspace,
)

router = APIRouter(prefix="/workspaces", tags=["workspaces"])

NOT_FOUND = "Workspace not found"


@router.post("", response_model=Workspace_response, status_code=status.HTTP_201_CREATED)
def create_workspace_route(
    body: Workspace_create,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return create_workspace(db, current_user.id, body.name)


@router.post(
    "/{workspace_id}/documents",
    response_model=DocumentResponse,
    status_code=status.HTTP_201_CREATED,
)
def upload_document_route(
    file: UploadFile = File(...),
    workspace=Depends(get_owned_workspace),
    db: Session = Depends(get_db),
):
    try:
        return save_upload(db, workspace.id, file)
    except UploadError as e:
        raise HTTPException(status_code=e.status_code, detail=e.message)
        

@router.get("", response_model=list[Workspace_response])
def list_workspaces_route(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return list_workspaces(db, current_user.id)




@router.get("/{workspace_id}", response_model=Workspace_response)
def get_workspace_route(
    workspace_id: int,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    workspace = get_workspace_for_user(db, workspace_id, current_user.id)
    if workspace is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=NOT_FOUND)
    return workspace




@router.get("/{workspace_id}/documents")
def list_documents_route(
    workspace=Depends(get_owned_workspace),
    db: Session = Depends(get_db),
):
    return list_documents_service(db, workspace.id)




@router.get("/{workspace_id}/check", response_model=Workspace_response)
def check_owned(workspace=Depends(get_owned_workspace)):
    return workspace



@router.get("/{workspace_id}/documents", response_model=list[DocumentResponse])



@router.patch("/{workspace_id}", response_model=Workspace_response)
def rename_workspace_route(
    workspace_id: int,
    body: Workspace_update,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    workspace = rename_workspace(db, workspace_id, current_user.id, body.name)
    if workspace is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=NOT_FOUND)
    return workspace




@router.delete("/{workspace_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_workspace_route(
    workspace_id: int,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if not delete_workspace(db, workspace_id, current_user.id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=NOT_FOUND)
    return Response(status_code=status.HTTP_204_NO_CONTENT)