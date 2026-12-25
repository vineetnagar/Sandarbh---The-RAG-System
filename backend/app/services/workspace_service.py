from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.workspace import Workspace

def create_workspace(db: Session, user_id: int, name: str) -> Workspace:
    new_workspace = Workspace(user_id=user_id, name=name)
    db.add(new_workspace)
    db.commit()
    db.refresh(new_workspace)
    return new_workspace

def list_workspace(db: Session, user_id: str):
    query = select(Workspace).where(Workspace.user_id == user_id).order_by(Workspace.created_at.desc())
    return db.execute(query).scalars().all()