from langchain_core.documents import Document
from medibot.decorators.performance import log_execution_time

class RetrievalService:

    def __init__( self,
        vector_store,
        embedder,
        sparse_embedder,
        reranker
    ):
        self.embedder = embedder
        self.sparse_embedder = sparse_embedder
        self.vector_store = vector_store
        self.reranker = reranker

    def close(self):
        self.vector_store.close()

    @log_execution_time("Hybrid Search")
    def retrieve(
            self,
            question: str,
            user_role: str,
            limit: int = 10
    ):

        query_embedding = self.embedder.embed(
            question
        )

        sparse_embedding = self.sparse_embedder.embed(question)

        results = self.vector_store.search(
            dense_embedding=query_embedding,
            sparse_embedding=sparse_embedding,
            user_role=user_role,
            limit=limit
        )

        print("\n===== RETRIEVAL RESULTS =====")

        for i, result in enumerate(results, start=1):
            payload = result.payload or {}

            print(f"\nRank #{i}")
            print(f"Retrieval Score: {result.score:.4f}")
            print(f"Document: {payload.get('source_document', 'N/A')}")
            print(f"Section: {payload.get('section_title', 'N/A')}")
            print(f"Roles: {payload.get('access_roles', [])}")
            print(f"Text: {payload.get('text', '')[:300]}")

        rank_lookup = {
            result.id: idx
            for idx, result in enumerate(results, start=1)
        }

        top_chunks = self.reranker.rerank(
            query=question,
            chunks=results,
            top_k=3
        )

        print("\n===== RERANKING COMPARISON =====")

        for new_rank, chunk in enumerate(top_chunks, start=1):
            original_rank = rank_lookup.get(chunk.id)

            print(
                f"Original Rank={original_rank} "
                f"-> New Rank={new_rank} "
                f"| Retrieval Score={chunk.score:.4f}"
            )

        return [
            Document(
                page_content=chunk.payload["text"],
                metadata=chunk.payload
            )
            for chunk in top_chunks
        ]