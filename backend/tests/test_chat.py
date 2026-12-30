import json
import uuid

from fastapi.testclient import TestClient

from app.main import app
from app.services import chat_service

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


def parse_sse(text: str) -> list[tuple[str, dict]]:
    events = []
    for block in text.strip().split("\n\n"):
        lines = block.split("\n")
        name = lines[0].removeprefix("event: ")
        data = json.loads(lines[1].removeprefix("data: "))
        events.append((name, data))
    return events


def test_chat_streams_and_saves(monkeypatch):
    chunks = [{"document_id": 1, "filename": "a.pdf", "page": 3, "text": "ML learns from data."}]
    monkeypatch.setattr(chat_service, "retrieve", lambda db, ws, q, top_k=5: chunks)
    monkeypatch.setattr(
        chat_service, "stream_llm", lambda messages: iter(["ML ", "learns ", "from data."])
    )

    headers, ws = make_user()
    r = client.post(f"/workspaces/{ws}/chat", json={"question": "What is ML?"}, headers=headers)
    assert r.status_code == 200
    assert r.headers["content-type"].startswith("text/event-stream")

    events = parse_sse(r.text)
    names = [n for n, _ in events]
    assert names[0] == "meta" and names[-1] == "done"
    assert "".join(d["text"] for n, d in events if n == "token") == "ML learns from data."
    conv_id = events[0][1]["conversation_id"]

    r = client.get(f"/workspaces/{ws}/conversations/{conv_id}", headers=headers)
    msgs = r.json()["messages"]
    assert [m["role"] for m in msgs] == ["user", "assistant"]
    assert msgs[1]["content"] == "ML learns from data."
    assert msgs[1]["sources"][0]["page"] == 3

    src = msgs[1]["sources"][0]
    assert src["document_id"] == 1
    assert src["filename"] == "a.pdf"
    assert src["snippet"] == "ML learns from data."

    headers_b, ws_b = make_user()
    r = client.post(
        f"/workspaces/{ws_b}/chat",
        json={"question": "hi", "conversation_id": conv_id},
        headers=headers_b,
    )
    assert r.status_code == 404


def test_chat_says_not_found_without_calling_the_model(monkeypatch):
    monkeypatch.setattr(chat_service, "retrieve", lambda db, ws, q, top_k=5: [])

    def boom(messages):
        raise AssertionError("model must not be called")

    monkeypatch.setattr(chat_service, "stream_llm", boom)

    headers, ws = make_user()
    r = client.post(f"/workspaces/{ws}/chat", json={"question": "Mars?"}, headers=headers)
    events = parse_sse(r.text)
    text = "".join(d["text"] for n, d in events if n == "token")
    assert text == chat_service.NOT_FOUND_ANSWER


def test_sources_are_deduplicated_and_saved(monkeypatch):
    chunks = [
        {"document_id": 1, "filename": "a.pdf", "page": 3, "text": "First part of page three."},
        {"document_id": 1, "filename": "a.pdf", "page": 3, "text": "Second part of page three."},
        {"document_id": 2, "filename": "b.pdf", "page": 7, "text": "Something else. " * 30},
    ]
    monkeypatch.setattr(chat_service, "retrieve", lambda db, ws, q, top_k=5: chunks)
    monkeypatch.setattr(chat_service, "stream_llm", lambda messages: iter(["Answer."]))

    headers, ws = make_user()
    r = client.post(f"/workspaces/{ws}/chat", json={"question": "Q?"}, headers=headers)
    events = parse_sse(r.text)

    live = next(d for n, d in events if n == "sources")
    assert [(s["document_id"], s["page"]) for s in live] == [(1, 3), (2, 7)]  
    assert live[0]["snippet"] == "First part of page three."                   
    assert len(live[1]["snippet"]) <= 203                                       

    conv_id = events[0][1]["conversation_id"]
    r = client.get(f"/workspaces/{ws}/conversations/{conv_id}", headers=headers)
    assert r.json()["messages"][1]["sources"] == live


def test_not_found_answer_has_no_sources(monkeypatch):
    monkeypatch.setattr(chat_service, "retrieve", lambda db, ws, q, top_k=5: [])

    headers, ws = make_user()
    r = client.post(f"/workspaces/{ws}/chat", json={"question": "Mars?"}, headers=headers)
    events = parse_sse(r.text)
    conv_id = events[0][1]["conversation_id"]

    r = client.get(f"/workspaces/{ws}/conversations/{conv_id}", headers=headers)
    assistant = r.json()["messages"][1]
    assert assistant["sources"] == []        