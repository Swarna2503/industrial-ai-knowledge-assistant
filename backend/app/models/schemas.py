# backend/app/models/schemas.py
from pydantic import BaseModel
from typing import List, Optional


class Source(BaseModel):
    type: str  # "document" | "snowflake" | "graph"
    identifier: str
    description: Optional[str] = None


class QueryRequest(BaseModel):
    question: str


class QueryResponse(BaseModel):
    answer: str
    sources: List[Source] = []
