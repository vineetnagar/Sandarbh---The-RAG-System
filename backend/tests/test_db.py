from app.database.connection import get_connection_db

conn = get_connection_db()

print("Database connected successfully!")

conn.close()