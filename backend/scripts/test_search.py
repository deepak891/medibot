from medibot.adapters.embedding_adapter import EmbeddingAdapter
from medibot.adapters.qdrant_adapter import QdrantAdapter
from medibot.adapters.rerank_adapter import RerankerAdapter
from medibot.adapters.sparse_embedding_adapter import SparseEmbeddingAdapter
from medibot.services.retrieval_service import (
    RetrievalService
)
qdrant = QdrantAdapter();
service = RetrievalService(
    vector_store=qdrant,
    embedder=EmbeddingAdapter(),
    sparse_embedder=SparseEmbeddingAdapter(),
    reranker=RerankerAdapter())

try:

    results = service.retrieve(
        question="How many annual leave permanent employee have",
        user_role=""
    )

    print()

    for idx, result in enumerate(results, start=1):
        print("=" * 80)
        print(f"Rank: {idx}")
        print(f"Score: {result.score}")
        print(
            f"Section: "
            f"{result.payload['section_title']}"
        )
        print(
            f"Document: "
            f"{result.payload['source_document']}"
        )
        print()
        print(result.payload["text"])
        print()
finally:
    service.close()