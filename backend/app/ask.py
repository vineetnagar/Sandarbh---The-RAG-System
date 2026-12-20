import sys

from app.core.database import SessionLocal
from app.services.ai.retrieval_service import search_similar_chunks
from app.services.ai.llm_service import generate_answer, NOT_FOUND_MESSAGE

WORKSPACE_ID = 1       
MAX_DISTANCE = 0.6     


def main():
    question = " ".join(sys.argv[1:]) or input("Question: ")

    db = SessionLocal()
    try:
        chunks = search_similar_chunks(db, WORKSPACE_ID, question, limit=5)
    finally:
        db.close()

    for c in chunks:
        print(f"[debug] {c['filename']} p{c['page']} distance={c['distance']:.3f}")

    relevant = [c for c in chunks if c["distance"] <= MAX_DISTANCE]
    answer = generate_answer(question, relevant)

    print("\nAnswer:")
    print(answer)

    if NOT_FOUND_MESSAGE not in answer:
        sources = sorted({(c["filename"], c["page"]) for c in relevant})
        print("\nSources:")
        for filename, page in sources:
            print(f"- {filename}, page {page}")


if __name__ == "__main__":
    main()