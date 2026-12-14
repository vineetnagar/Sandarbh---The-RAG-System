import ollama
from app.services.chunking_service import chunk_extracted_pages

def embed_chunks(chunks):
    embedded_chunks = []
    for chunk in chunks:
        embedding = ollama.embed(
            model="nomic-embed-text",
            input=chunk["chunk"]
        )
        vector = embedding["embeddings"][0]
        chunk["embedding"] = vector
        embedded_chunks.append(chunk)
    return embedded_chunks

def embed_question_chunks(question):
        embedding = ollama.embed(
           model="nomic-embed_text",
           input=question
        )
        vector = embedding["embeddings"][0]
        return vector

        