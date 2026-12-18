
import ollama
from app.services.retrieval_service import search_similar_chunks

def generate_llm_answer(question, document_id):
    pdf_answer = search_similar_chunks(question, document_id)

    context = ""

    for chunk in pdf_answer:
        context += chunk[0] + "\n"

    if not context:
        return "I couldn't find this information in the document."

    prompt = f"""
    Answer the question using ONLY the provided PDF context.

    If the answer is not available in the context,
    say: "I couldn't find this information in the document."

    PDF Context:
    {context}

    User Question:
    {question}
    """

    response = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    answer = response["message"]["content"]

    return answer
