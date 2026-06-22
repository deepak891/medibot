from medibot.adapters.sparse_embedding_adapter import SparseEmbeddingAdapter
from medibot.adapters.embedding_adapter import (EmbeddingAdapter)
from medibot.adapters.qdrant_adapter import (QdrantAdapter)
from medibot.services.ingestion_service import (IngestionService)
from documents import DOCUMENTS

ingestion = IngestionService()
embedder = EmbeddingAdapter()
sparse_embedder = SparseEmbeddingAdapter()
qdrant = QdrantAdapter()

qdrant.create_collection()
total_chunks = 0

qdrant.create_collection()

try:
    for document in DOCUMENTS:
        chunks = ingestion.build_document_chunks(
            document_path=document["path"],
            collection=document["collection"],
            access_roles=document["roles"]
        )
        print(f"Built {len(chunks)} chunks")
        total_chunks += len(chunks)

        for chunk in chunks:

            embedding = embedder.embed(
                chunk.text
            )
            sparse_vector = sparse_embedder.embed(
                chunk.embedding_text
            )

            qdrant.insert_chunk(
                chunk,
                embedding,
                sparse_vector
            )

    print(
        f"Inserted {total_chunks} chunks"
    )

finally:
    qdrant.close()

