from app.core.database import SessionLocal
from app.models.user import User
from app.models.workspace import Workspace

db = SessionLocal()
try:
    user = User(
        name="Vineet",
        email="test@example.com",
        password_hash="dummy-hash-for-testing",
    )
    db.add(user)
    db.flush()  

    ws = Workspace(user_id=user.id, name="Test Workspace")
    db.add(ws)
    db.commit()

    print("User id:", user.id)
    print("Workspace id:", ws.id)
finally:
    db.close()