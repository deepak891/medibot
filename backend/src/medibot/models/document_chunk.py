from dataclasses import dataclass


@dataclass
class DocumentChunk:
    text: str
    embedding_text: str

    section_title: str
    chunk_type: str

    source_document: str
    collection: str 
    page_number: int | None

    access_roles: list[str]
    is_public: bool = False