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

chunks = service.get_chunks(str(pdf_path))

print(f"\nTotal Chunks: {len(chunks)}\n")

for chunk in chunks:
    print(type(chunk))
    print(chunk)

for i, chunk in enumerate(chunks[:5], start=1):
    print("=" * 80)
    print(f"CHUNK {i}")
    print("=" * 80)

    print(chunk.text[:1000])
    print()