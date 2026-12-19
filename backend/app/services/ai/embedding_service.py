import ollama

EMBEDDING_MODEL = "nomic-embed-text"


def embed_chunks(chunks):
    for chunk in chunks:
        result = ollama.embed(model=EMBEDDING_MODEL, input=chunk["chunk"])
        chunk["embedding"] = result["embeddings"][0]
    return chunks


def embed_question_chunks(question):
    result = ollama.embed(model=EMBEDDING_MODEL, input=question)
    return result["embeddings"][0]