import uuid
import pymupdf
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import delete, func, select
from app.core.database import SessionLocal
from app.main import app
from app.models.chunks import Chunk
from app.models.document import Document
from app.models.user import User
from app.services import ingestion_service
from app.services.storage_service import delete_workspace_folder, resolve_path

client = TestClient(app)
PASSWORD = "test-password-123"
FAKE_VECTOR = [0.1] * 768
PAGES = 50


def make_pdf(pages: int) -> bytes:
    pdf = pymupdf.open()
    for i in range(1, pages + 1):
        page = pdf.new_page()
        text = f"Page {i}. " + "This is sample study text about artificial intelligence. " * 12
        page.insert_textbox(pymupdf.Rect(50, 50, 545, 790), text, fontsize=11)
    data = pdf.tobytes()
    pdf.close()
    return data


@pytest.fixture()
def setup(monkeypatch):
    monkeypatch.setattr("app.api.workspace.enqueue_ingestion", lambda document_id: None)

    def fake_embed(chunks):
        for c in chunks:
            c["embedding"] = FAKE_VECTOR
        return chunks

    monkeypatch.setattr(ingestion_service, "embed_chunks", fake_embed)

    email = f"life-{uuid.uuid4().hex[:8]}@test.com"
    r = client.post("/auth/signup", json={"name": "life", "email": email, "password": PASSWORD})
    assert r.status_code == 201
    user_id = r.json()["id"]
    r = client.post("/auth/login", json={"email": email, "password": PASSWORD})
    headers = {"Authorization": f"Bearer {r.json()['access_token']}"}

    r = client.post("/workspaces", json={"name": "Lifecycle"}, headers=headers)
    assert r.status_code == 201
    ws_id = r.json()["id"]

    yield {"headers": headers, "ws_id": ws_id}

    delete_workspace_folder(ws_id)
    db = SessionLocal()
    db.execute(delete(User).where(User.id == user_id))
    db.commit()
    db.close()


def test_upload_ready_delete_cleanly(setup):
    headers, ws_id = setup["headers"], setup["ws_id"]

    r = client.post(
        f"/workspaces/{ws_id}/documents",
        files={"file": ("fifty.pdf", make_pdf(PAGES), "application/pdf")},
        headers=headers,
    )
    assert r.status_code == 201, r.text
    doc_id = r.json()["id"]
    assert r.json()["status"] == "queued"
    assert "file_path" not in r.json()

    db = SessionLocal()
    stored = resolve_path(db.get(Document, doc_id).file_path)
    assert stored.exists()
    db.close()

    ingestion_service.process_document(doc_id)

    r = client.get(f"/workspaces/{ws_id}/documents/{doc_id}", headers=headers)
    assert r.status_code == 200
    assert r.json()["status"] == "ready"
    assert r.json()["page_count"] == PAGES
    assert r.json()["error_message"] is None

    db = SessionLocal()
    chunk_count = db.execute(
        select(func.count()).select_from(Chunk).where(Chunk.document_id == doc_id)
    ).scalar_one()
    pages_with_chunks = db.execute(
        select(func.count(func.distinct(Chunk.page))).where(Chunk.document_id == doc_id)
    ).scalar_one()
    db.close()
    assert chunk_count >= PAGES
    assert pages_with_chunks == PAGES

    r = client.delete(f"/workspaces/{ws_id}/documents/{doc_id}", headers=headers)
    assert r.status_code == 204

    r = client.get(f"/workspaces/{ws_id}/documents/{doc_id}", headers=headers)
    assert r.status_code == 404

    db = SessionLocal()
    assert db.get(Document, doc_id) is None
    assert db.execute(
        select(func.count()).select_from(Chunk).where(Chunk.document_id == doc_id)
    ).scalar_one() == 0
    db.close()
    assert not stored.exists()

    r = client.delete(f"/workspaces/{ws_id}/documents/{doc_id}", headers=headers)
    assert r.status_code == 404