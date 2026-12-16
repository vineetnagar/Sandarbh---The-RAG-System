class document_table:
    def __init__(self, id, workspace_id, uploaded_by, filename, filepath,status,  created_at):
        self.id= id,
        self.workspace_id = workspace_id
        self.uploaded_by = uploaded_by
        self.filename = filename
        self.filepath = filepath
        self.status = status
        self.created_at = created_at