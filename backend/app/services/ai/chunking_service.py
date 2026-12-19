from app.services.ai.pdf_service import extract_pdf_text
def create_chunks(text, chunk_size, overlap):
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap

    return chunks


def chunk_extracted_pages(pages, chunk_size, overlap):
    all_chunks = []

    for page in pages:
        chunks = create_chunks(page["text"], chunk_size, overlap)

        for chunk in chunks:
            all_chunks.append({
                "page": page["page"],
                "chunk": chunk
            })

    return all_chunks


if __name__ == "__main__":
    pages = extract_pdf_text("./uploads/sample.pdf")

    result = chunk_extracted_pages(pages, 80, 20)

    for i, item in enumerate(result, start=1):
        print(f"Chunk {i} | Page {item['page']}")
        print(item["chunk"])
        print("----------------")
