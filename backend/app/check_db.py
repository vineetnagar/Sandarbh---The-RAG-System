from sqlalchemy import func, select

from app.core.database import SessionLocal
from app.models.chunks import Chunk

db = SessionLocal()
rows = db.execute(
    select(Chunk.workspace_id, func.count()).group_by(Chunk.workspace_id)
).all()
print(rows)
db.close()