from pydantic import BaseModel
from typing import Optional


class DocumentCreate(BaseModel):
    title: str
    content: str
    category: Optional[str] = "general"


class SearchRequest(BaseModel):
    query: str
    category: Optional[str] = None
    limit: int = 3