import ollama
from app.service.chunking_services import chunk_extracted_pages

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


