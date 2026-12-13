from app.database.connection import get_connection_db

def create_documents_table():
    conn = get_connection_db()

    try:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS documents (
                id SERIAL PRIMARY KEY,
                workspace_id INTEGER,
                uploaded_by INTEGER,
                filename VARCHAR(150),
                filepath VARCHAR(200),
                status VARCHAR(30) DEFAULT 'pending',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
        """)

        conn.commit()
        print("Documents table created successfully!")

    finally:
        conn.close()

def create_chunks_table():
    conn = get_connection_db()

    try:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS chunks (
                id SERIAL PRIMARY KEY,
                document_id INTEGER,
               chunk_index INTEGER
               page_number INTEGER
               content VARCHAR(500)
               embedding INTEGER
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
        """)

        conn.commit()
        print("Chunks table created successfully!")

    finally:
        conn.close()
