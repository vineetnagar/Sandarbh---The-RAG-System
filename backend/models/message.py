class message_table:
    def __init__(self, id, conversation_id, role, content, created_at):
        self.id = id
        self.conversation_id = conversation_id
        self.role = role
        self.content = content
        self.created_at =  created_at