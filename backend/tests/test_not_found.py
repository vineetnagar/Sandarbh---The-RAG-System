import json
import uuid
from fastapi.testclient import TestClient
from app.core.database import SessionLocal
from app.main import app
from app.models.chunks import Chunk
from app.models.document import Document
from app.services import chat_service

client = TestClient(app)
DIM = 768


def vec(i: int) -> list[float]:
    v = [0.0] * DIM
    v[i] = 1.0
    return v


def make_user():
    email = f"{uuid.uuid4().hex[:8]}@example.com"
    password = "Passw0rd!123"
    r = client.post("/auth/signup", json={"name": "T", "email": email, "password": password})
    assert r.status_code == 201, r.text
    r = client.post("/auth/login", json={"email": email, "password": password})
    headers = {"Authorization": f"Bearer {r.json()['access_token']}"}
    r = client.post("/workspaces", json={"name": "WS"}, headers=headers)
    return headers, r.json()["id"]


def add_document(workspace_id: int, filename: str, pages: dict[int, list[float]]):
    """pages = {page_number: embedding}"""
    db = SessionLocal()
    try:
        doc = Document(
            workspace_id=workspace_id, filename=filename, file_path="x.pdf", status="ready"
        )
        db.add(doc)
        db.flush()
        for page, embedding in pages.items():
            db.add(
                Chunk(
                    document_id=doc.id,
                    workspace_id=workspace_id,
                    page=page,
                    text=f"text of page {page}",
                    embedding=embedding,
                )
            )
        db.commit()
    finally:
        db.close()


def events_of(text: str) -> list[tuple[str, dict | list]]:
    out = []
    for block in text.strip().split("\n\n"):
        lines = block.split("\n")
        out.append((lines[0].removeprefix("event: "), json.loads(lines[1].removeprefix("data: "))))
    return out


def test_only_close_chunks_are_used(monkeypatch):
    monkeypatch.setattr(chat_service.settings, "max_chunk_distance", 0.6)
    monkeypatch.setattr(chat_service, "embed_question", lambda text: vec(0))  
    monkeypatch.setattr(chat_service, "stream_llm", lambda messages: iter(["Yes."]))

    headers, ws = make_user()
    add_document(ws, "a.pdf", {1: vec(0), 2: vec(1)})      

    r = client.post(f"/workspaces/{ws}/chat", json={"question": "Q?"}, headers=headers)
    sources = next(d for n, d in events_of(r.text) if n == "sources")
    assert [s["page"] for s in sources] == [1]              

    client.delete(f"/workspaces/{ws}", headers=headers)


def test_nothing_relevant_means_i_dont_know_and_no_model_call(monkeypatch):
    monkeypatch.setattr(chat_service.settings, "max_chunk_distance", 0.6)
    monkeypatch.setattr(chat_service, "embed_question", lambda text: vec(2))   

    def boom(messages):
        raise AssertionError("model must not be called")

    monkeypatch.setattr(chat_service, "stream_llm", boom)

    headers, ws = make_user()
    add_document(ws, "a.pdf", {1: vec(0), 2: vec(1)})

    r = client.post(f"/workspaces/{ws}/chat", json={"question": "Mars?"}, headers=headers)
    events = events_of(r.text)
    answer = "".join(d["text"] for n, d in events if n == "token")
    assert answer == chat_service.NOT_FOUND_ANSWER
    assert next(d for n, d in events if n == "sources") == []

    conv_id = events[0][1]["conversation_id"]
    r = client.get(f"/workspaces/{ws}/conversations/{conv_id}", headers=headers)
    saved = r.json()["messages"][1]
    assert saved["content"] == chat_service.NOT_FOUND_ANSWER
    assert saved["sources"] == []

    client.delete(f"/workspaces/{ws}", headers=headers)


def test_other_users_chunks_are_never_returned(monkeypatch):
    monkeypatch.setattr(chat_service.settings, "max_chunk_distance", 0.6)
    monkeypatch.setattr(chat_service, "embed_question", lambda text: vec(0))

    headers_a, ws_a = make_user()
    headers_b, ws_b = make_user()
    add_document(ws_a, "secret.pdf", {1: vec(0)})           

    db = SessionLocal()
    try:
        assert chat_service.retrieve(db, ws_b, "anything") == []
        assert len(chat_service.retrieve(db, ws_a, "anything")) == 1
    finally:
        db.close()

    client.delete(f"/workspaces/{ws_a}", headers=headers_a)
    client.delete(f"/workspaces/{ws_b}", headers=headers_b)