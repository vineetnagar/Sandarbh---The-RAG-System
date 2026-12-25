from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime

class Workspace_create(BaseModel):
    name: str = Field(min_length=1, max_length=200)

class Workspace_update(BaseModel):
    name: str = Field(min_length=1, max_length=200)

class Workspace_response(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str
    created_at: datetime 