import sys

from app.core.database import SessionLocal
from app.services import chat_service


def main():
    workspace_id = int(sys.argv[1])
    question = sys.argv[2]
    db = SessionLocal()
    try:
        for r in chat_service.search_with_distance(db, workspace_id, question, top_k=5):
            print(f"{r['distance']:.3f}  {r['filename']} p{r['page']}  {r['text'][:60]!r}")
    finally:
        db.close()


if __name__ == "__main__":
    main()