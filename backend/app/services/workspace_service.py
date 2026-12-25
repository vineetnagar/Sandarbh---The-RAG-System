from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.workspace import Workspace

def create_workspace(db: Session, user_id: int, name: str) -> Workspace:
    new_workspace = Workspace(user_id=user_id, name=name)
    db.add(new_workspace)
    db.commit()
    db.refresh(new_workspace)
    return new_workspace

def list_workspaces(db: Session, user_id: int):
    query = select(Workspace).where(Workspace.user_id == user_id).order_by(Workspace.created_at.desc())
    return db.execute(query).scalars().all()

def get_workspace_for_user(db:Session, workspace_id: int, user_id: int): 
    query = select(Workspace).where(Workspace.user_id == user_id , Workspace.workspace_id == workspace_id)
    return db.execute(query).scalar_one_or_none()
        
    
def rename_workspace(db:Session, workspace_id: int,
    user_id: int,
    name: str):
    workspace = get_workspace_for_user(db, workspace_id, user_id)

    if workspace is None:
        return None

    workspace.name = name
    db.commit()
    db.refresh(workspace)
    return workspace

def delete_workspace(db: Session,  workspace_id: int,
    user_id: int):

    workspace = get_workspace_for_user(db, workspace_id, user_id)

    if workspace is None:
        return None

    db.delete(workspace)
    db.commit()
    return True
