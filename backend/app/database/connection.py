import os
from dotenv import load_dotenv
import psycopg

load_dotenv(r"D:\Sandarbh-RAG\.env", override=True)

def get_connection_db():

    conn = psycopg.connect(
        host=os.getenv("POSTGRES_HOST"),
        port=os.getenv("POSTGRES_PORT"),
        dbname=os.getenv("POSTGRES_DB"),
        user=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD")
    )

    return conn