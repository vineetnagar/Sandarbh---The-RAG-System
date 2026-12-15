from app.database.connection import get_connection_db
from app.services.embedding_service import embed_question_chunks
import psycopg

def search_similar_chunks(question, document_id):
    question_vector = embed_question_chunks(question)

    conn = get_connection_db()

    try:
         with conn.cursor() as cursor:

            cursor.execute("""
                SELECT
                    content,
                    page_number,
                    embedding <=> %s::vector AS distance
                FROM chunks
                WHERE document_id = %s
                ORDER BY embedding <=> %s::vector
                LIMIT 5;
            """, (str(question_vector), document_id, str(question_vector)))

            results = cursor.fetchall()

            return results

    finally:
        conn.close()


