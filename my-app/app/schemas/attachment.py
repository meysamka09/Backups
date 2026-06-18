from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class AttachmentCreate(BaseModel):
    task_id: int

class AttachmentResponse(BaseModel):
    id: int
    filename: str
    original_filename: str
    file_size: int
    file_type: str
    task_id: int
    user_id: int
    created_at: datetime

    class Config:
        from_attributes = True
