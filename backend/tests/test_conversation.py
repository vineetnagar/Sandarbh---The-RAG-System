import uuid

from fastapi.testclient import TestClient

from app.core.database import SessionLocal
from app.main import app
from app.models.conversation import Conversation
from app.services import conversation_service as svc

client = TestClient(app)


def make_user():
    email = f"{uuid.uuid4().hex[:8]}@example.com"
    password = "Passw0rd!123"

    r = client.post("/auth/signup", json={"name": "T", "email": email, "password": password})
    assert r.status_code == 201, r.text

    r = client.post("/auth/login", json={"email": email, "password": password})
    assert r.status_code == 200, r.text
    headers = {"Authorization": f"Bearer {r.json()['access_token']}"}

    r = client.post("/workspaces", json={"name": "WS"}, headers=headers)
    assert r.status_code == 201, r.text
    return headers, r.json()["id"]


def test_conversations_are_saved_per_user():
    headers_a, ws_a = make_user()
    headers_b, ws_b = make_user()

    # A creates a conversation
    r = client.post(
        f"/workspaces/{ws_a}/conversations", json={"title": "My chat"}, headers=headers_a
    )
    assert r.status_code == 201, r.text
    conv_id = r.json()["id"]

    # add two messages through the service (the ask route will do this later)
    db = SessionLocal()
    try:
        conv = db.get(Conversation, conv_id)
        svc.add_message(db, conv, "user", "What is ML?")
        svc.add_message(
            db, conv, "assistant", "ML is...", sources=[{"filename": "a.pdf", "page": 3}]
        )
    finally:
        db.close()

    # A can read them, in order, with sources
    r = client.get(f"/workspaces/{ws_a}/conversations/{conv_id}", headers=headers_a)
    assert r.status_code == 200, r.text
    msgs = r.json()["messages"]
    assert [m["role"] for m in msgs] == ["user", "assistant"]
    assert msgs[1]["sources"][0]["page"] == 3

    # A's list contains it
    r = client.get(f"/workspaces/{ws_a}/conversations", headers=headers_a)
    assert r.json()["total"] == 1

    # B cannot read it, not even through B's own workspace id
    r = client.get(f"/workspaces/{ws_a}/conversations/{conv_id}", headers=headers_b)
    assert r.status_code == 404
    r = client.get(f"/workspaces/{ws_b}/conversations/{conv_id}", headers=headers_b)
    assert r.status_code == 404

    # B cannot delete it, A can
    r = client.delete(f"/workspaces/{ws_b}/conversations/{conv_id}", headers=headers_b)
    assert r.status_code == 404
    r = client.delete(f"/workspaces/{ws_a}/conversations/{conv_id}", headers=headers_a)
    assert r.status_code == 204
    r = client.get(f"/workspaces/{ws_a}/conversations/{conv_id}", headers=headers_a)
    assert r.status_code == 404