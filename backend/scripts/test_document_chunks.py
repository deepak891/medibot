from pathlib import Path

from medibot.services.ingestion_service import IngestionService

pdf_path = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "documents"
    / "general"
    / "general_faqs.pdf"
)

service = IngestionService()

chunks = service.build_document_chunks(
    pdf_path=str(pdf_path),
    collection="general",
    access_roles=["employee"]
)

print(chunks[0])