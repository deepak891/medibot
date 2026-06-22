# models/responses.py

from pydantic import BaseModel


class SourceResponse(BaseModel):
    source_document: str
    section_title: str
    collection: str


class ChatResponse(BaseModel):
    answer: str
    sources: list[SourceResponse]
    retrieval_type: str
    role: str
    blocked: bool = False
    blocked_collection: str | None = None
