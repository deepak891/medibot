from pathlib import Path

from medibot.adapters.embedding_adapter import EmbeddingAdapter
from medibot.services.ingestion_service import IngestionService

pdf_path = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "documents"
    / "general"
    / "general_faqs.pdf"
)

ingestion_service = IngestionService()

chunks = ingestion_service.build_document_chunks(
    pdf_path=str(pdf_path),
    collection="general",
    access_roles=["employee"]
)

embedding_adapter = EmbeddingAdapter()

first_chunk = chunks[0]

embedding = embedding_adapter.embed(
    first_chunk.text
)

print(f"Chunk Title: {first_chunk.section_title}")
print(f"Embedding Dimensions: {len(embedding)}")
print(f"First 10 values: {embedding[:10]}")