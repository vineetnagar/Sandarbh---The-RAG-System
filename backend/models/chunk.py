class chunk_table:
    def __init__(self, id, document_id, chunk_index, page_number, content, embedding, created_at):
        self.id = id
        self.document_id = document_id
        self.chunk_index = chunk_index
        self.page_number = page_number
        self.content = content
        self.embedding = embedding
        self.created_at = created_at