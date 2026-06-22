from medibot.adapters.embedding_adapter import EmbeddingAdapter
from medibot.adapters.llm_adapter import LLMAdapter
from medibot.adapters.qdrant_adapter import QdrantAdapter
from medibot.adapters.rerank_adapter import RerankerAdapter
from medibot.adapters.sparse_embedding_adapter import SparseEmbeddingAdapter
from medibot.adapters.sqlite_adapter import SqlAdapter

from medibot.services.answer_generation_service import AnswerGenerationService
from medibot.services.hybrid_rag_service import HybridRagService
from medibot.services.retrieval_service import RetrievalService
from medibot.services.sql_rag_service import SqlRagService


class RagFactory:

    _hybrid_rag = None
    _sql_rag = None

    @classmethod
    def hybrid_rag(cls):

        if cls._hybrid_rag is None:

            retrieval_service = RetrievalService(
                vector_store=QdrantAdapter(),
                embedder=EmbeddingAdapter(),
                sparse_embedder=SparseEmbeddingAdapter(),
                reranker=RerankerAdapter()
            )

            answer_service = AnswerGenerationService(
                LLMAdapter()
            )

            cls._hybrid_rag = HybridRagService(
                retrieval_service,
                answer_service
            )

        return cls._hybrid_rag

    @classmethod
    def sql_rag(cls):

        if cls._sql_rag is None:

            cls._sql_rag = SqlRagService(
                sql_adapter=SqlAdapter(
                    "sqlite:///data/db/mediassist.db"
                ),
                llm_adapter=LLMAdapter()
            )

        return cls._sql_rag