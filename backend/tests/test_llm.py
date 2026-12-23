
from app.services.ai.llm_service import generate_answer

question = "What is Machine Learning?"
document_id = 1  # Use the actual ID of your uploaded PDF

answer = generate_answer(question, document_id)

print("\nQuestion:")
print(question)

print("\nLLM Answer:")
print(answer)
