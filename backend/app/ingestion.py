import sys
from pathlib import Path

from app.core.database import SessionLocal
from app.models.chunks import Chunk
from app.models.document import Document
from app.services.ai.pdf_service import extract_pdf_text
from app.services.ai.chunking_service import chunk_extracted_pages
from app.services.ai.embedding_service import embed_chunks

WORKSPACE_ID = 1
CHUNK_SIZE = 800
OVERLAP = 100


def main():
    pdf_path = sys.argv[1] if len(sys.argv) > 1 else "./uploads/sample.pdf"

    pages = extract_pdf_text(pdf_path)
    chunks = chunk_extracted_pages(pages, CHUNK_SIZE, OVERLAP)
    print(f"Extracted {len(pages)} pages, {len(chunks)} chunks")

    chunks = embed_chunks(chunks)  

    db = SessionLocal()
    try:
        doc = Document(
            filename=Path(pdf_path).name,
            file_path=str(pdf_path),
            page_count=len(pages),
            workspace_id=WORKSPACE_ID,
        )
        db.add(doc)
        db.flush()  

        for c in chunks:
            db.add(Chunk(
                document_id=doc.id,
                workspace_id=WORKSPACE_ID,
                page=c["page"],
                text=c["chunk"],
                embedding=c["embedding"],
            ))

        doc.status = "ready"
        db.commit()
        print(f"Stored {len(chunks)} chunks for {doc.filename}")
    finally:
        db.close()


if __name__ == "__main__":
    main()