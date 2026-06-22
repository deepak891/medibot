from medibot.adapters.embedding_adapter import EmbeddingAdapter
from medibot.adapters.llm_adapter import LLMAdapter
from medibot.adapters.qdrant_adapter import QdrantAdapter
from medibot.adapters.rerank_adapter import RerankerAdapter
from medibot.adapters.sparse_embedding_adapter import SparseEmbeddingAdapter
from medibot.services.answer_generation_service import AnswerGenerationService
from medibot.services.retrieval_service import RetrievalService

llm_adapter = LLMAdapter()
service = AnswerGenerationService(llm_adapter)
quadrant = QdrantAdapter()
try:
    retrievalService = RetrievalService(
        vector_store=quadrant,
        embedder=EmbeddingAdapter(),
        sparse_embedder=SparseEmbeddingAdapter(),
        reranker=RerankerAdapter())

    question = "what is the correct IV cannula size for a paediatric patient under 5kg?"
    results = retrievalService.retrieve(
        question=question,
        user_role="nurse"
    )
    answer = service.generate(
        question=question, context=results )

    print("*" * 50)
    print(answer)
finally:
    quadrant.close()