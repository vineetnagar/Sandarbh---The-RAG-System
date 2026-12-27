import uuid

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import delete

from app.core.database import SessionLocal
from app.main import app
from app.models.chunks import Chunk
from app.models.document import Document
from app.models.user import User
from app.services.ai import retrieval_service
from app.services.ai.retrieval_service import search_similar_chunks
from app.services.document_service import get_document_in_workspace

client = TestClient(app)
PASSWORD = "test-password-123"
FAKE_VECTOR = [0.1] * 768  


def make_user(label: str):
    email = f"{label}-{uuid.uuid4().hex[:8]}@test.com"
    r = client.post("/auth/signup", json={"name": label, "email": email, "password": PASSWORD})
    assert r.status_code == 201
    user_id = r.json()["id"]

    r = client.post("/auth/login", json={"email": email, "password": PASSWORD})
    assert r.status_code == 200
    token = r.json()["access_token"]
    return {"id": user_id, "headers": {"Authorization": f"Bearer {token}"}}


def make_workspace(user, name: str) -> int:
    r = client.post("/workspaces", json={"name": name}, headers=user["headers"])
    assert r.status_code == 201
    return r.json()["id"]


@pytest.fixture()
def world(monkeypatch):
    monkeypatch.setattr(retrieval_service, "embed_question_chunks", lambda q: FAKE_VECTOR)

    a = make_user("alice")
    b = make_user("bob")
    ws_a = make_workspace(a, "Alice space")
    ws_b = make_workspace(b, "Bob space")

    db = SessionLocal()
    doc = Document(
        workspace_id=ws_a,
        filename="alice-secret.pdf",
        file_path="uploads/alice-secret.pdf",
        status="ready",
        page_count=1,
    )
    db.add(doc)
    db.flush()
    doc_id = doc.id
    db.add(
        Chunk(
            document_id=doc_id,
            workspace_id=ws_a,
            page=1,
            text="Alice private text",
            embedding=FAKE_VECTOR,
        )
    )
    db.commit()

    yield {"a": a, "b": b, "ws_a": ws_a, "ws_b": ws_b, "doc_id": doc_id, "db": db}

    db.execute(delete(User).where(User.id.in_([a["id"], b["id"]])))
    db.commit()
    db.close()


def test_a_can_list_own_documents(world):
    r = client.get(f"/workspaces/{world['ws_a']}/documents", headers=world["a"]["headers"])
    assert r.status_code == 200
    assert [d["filename"] for d in r.json()["items"]] == ["alice-secret.pdf"]
    assert r.json()["total"] == 1


def test_b_cannot_list_a_documents(world):
    r = client.get(f"/workspaces/{world['ws_a']}/documents", headers=world["b"]["headers"])
    assert r.status_code == 404


def test_b_cannot_delete_a_document(world):
    r = client.delete(
        f"/workspaces/{world['ws_a']}/documents/{world['doc_id']}",
        headers=world["b"]["headers"],
    )
    assert r.status_code == 404

    r = client.get(f"/workspaces/{world['ws_a']}/documents", headers=world["a"]["headers"])
    assert r.json()["total"] == 1


def test_a_delete_removes_document_and_chunks(world):
    r = client.delete(
        f"/workspaces/{world['ws_a']}/documents/{world['doc_id']}",
        headers=world["a"]["headers"],
    )
    assert r.status_code == 204

    db = world["db"]
    db.expire_all()
    assert get_document_in_workspace(db, world["doc_id"], world["ws_a"]) is None
    assert db.query(Chunk).filter(Chunk.document_id == world["doc_id"]).count() == 0



def test_b_own_workspace_shows_no_a_documents(world):
    r = client.get(f"/workspaces/{world['ws_b']}/documents", headers=world["b"]["headers"])
    assert r.status_code == 200
    assert r.json()["items"] == []
    assert r.json()["total"] == 0


def test_b_cannot_fetch_a_document_by_id(world):
    db = world["db"]
    assert get_document_in_workspace(db, world["doc_id"], world["ws_a"]) is not None
    assert get_document_in_workspace(db, world["doc_id"], world["ws_b"]) is None


def test_b_search_cannot_see_a_chunks(world):
    db = world["db"]
    mine = search_similar_chunks(db, world["ws_a"], "anything")
    assert [c["text"] for c in mine] == ["Alice private text"]

    leaked = search_similar_chunks(db, world["ws_b"], "anything")
    assert leaked == []


def test_no_token_is_rejected(world):
    r = client.get(f"/workspaces/{world['ws_a']}/documents")
    assert r.status_code == 401