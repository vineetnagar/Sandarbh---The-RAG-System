import os
from dotenv import load_dotenv
import psycopg
def get_connection_db():
    load_dotenv()

    Postgres_db = os.getenv("POSTGRES_DB")
    Postgres_user = os.getenv("POSTGRES_USER")
    Postgres_password = os.getenv("POSTGRES_PASSWORD")

    conn = with psycopg.connect(
        host="localhost",
        port=5432,
        dbname=Postgres_db,
        user=Postgres_user,
        password=Postgres_password
    ) 
    return conn
    
