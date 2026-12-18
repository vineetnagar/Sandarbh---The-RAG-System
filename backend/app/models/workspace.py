class WorkspaceTable:
    def __init__(self, id, user_id, name, description, created_at, updated_at):
        self.id = id
        self.user_id = user_id
        self.name = name
        self.description = description
        self.created_at = created_at
        self.updated_at = updated_at