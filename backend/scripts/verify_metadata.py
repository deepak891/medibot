from medibot.adapters.qdrant_adapter import QdrantAdapter

qdrant = QdrantAdapter()

results = qdrant.client.scroll(
    collection_name="mediassist"
)

payload = results[0][0].payload

required = [
    "source_document",
    "collection",
    "access_roles",
    "section_title",
    "chunk_type"
]

for field in required:
    print(field, field in payload)