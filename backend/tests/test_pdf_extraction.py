
import unittest
from app.services.ai.pdf_service import extract_pdf_text


class TestPDFExtraction(unittest.TestCase):

    def test_pdf_returns_pages(self):
        result = extract_pdf_text("./uploads/sample.pdf")

        self.assertIsInstance(result, list)
        self.assertGreater(len(result), 0)

    def test_page_number_is_preserved(self):
        result = extract_pdf_text("./uploads/sample.pdf")

        self.assertEqual(result[0]["page"], 1)

    def test_page_contains_text(self):
        result = extract_pdf_text("./uploads/sample.pdf")

        self.assertIsInstance(result[0]["text"], str)
        self.assertTrue(len(result[0]["text"]) > 0)


if __name__ == "__main__":
    unittest.main()
