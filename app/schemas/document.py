from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class DocumentBase(BaseModel):
    filename: str


class DocumentCreate(DocumentBase):
    pass


class DocumentResponse(DocumentBase):
    id: int
    file_path: str
    extracted_text: Optional[str] = None
    summary: Optional[str] = None
    keywords: Optional[str] = None
    analysis: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True