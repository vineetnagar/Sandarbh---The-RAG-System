
import unittest
from app.services.ai.chunking_service import chunk_extracted_pages


class TestChunkingExtraction(unittest.TestCase):

    def test_chunk_size(self):
        pages = [
            {
                "page": 1,
                "text": "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
            }
        ]

        result = chunk_extracted_pages(pages, 10, 2)

        for item in result:
            self.assertLessEqual(len(item["chunk"]), 10)

    def test_page_number(self):
        pages = [
            {"page": 1, "text": "First page content"},
            {"page": 2, "text": "Second page content"}
        ]

        result = chunk_extracted_pages(pages, 10, 2)

        for item in result:
            self.assertIn(item["page"], [1, 2])

    def test_overlap(self):
        text = "ABCDEFGHIJKLMNO"
        pages = [{"page": 1, "text": text}]

        result = chunk_extracted_pages(pages, 10, 3)

        first_chunk = result[0]["chunk"]
        second_chunk = result[1]["chunk"]

        self.assertEqual(first_chunk[-3:], second_chunk[:3])

    def test_multiple_pages(self):
        pages = [
            {"page": 1, "text": "First page content"},
            {"page": 2, "text": "Second page content"}
        ]

        result = chunk_extracted_pages(pages, 10, 2)

        page_numbers = set(item["page"] for item in result)

        self.assertEqual(page_numbers, {1, 2})


if __name__ == "__main__":
    unittest.main()
