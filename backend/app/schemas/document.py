from datetime import datetime

from pydantic import BaseModel, ConfigDict

from typing import List
class DocumentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    filename: str
    status: str
    error_message: str | None
    page_count: int | None
    created_at: datetime

class DocumentListResponse(BaseModel):
    items: List(DocumentResponse)
    total: int
    limit: int
    offset: int