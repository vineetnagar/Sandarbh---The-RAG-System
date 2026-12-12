
import pymupdf


def extract_pdf_text(pdf_path):
    doc = pymupdf.open(pdf_path)

    extracted_pages = []

    for page in doc:
        page_number = page.number + 1
        text = page.get_text()

        extracted_pages.append({
            "page": page_number,
            "text": text
        })

    doc.close()

    return extracted_pages
