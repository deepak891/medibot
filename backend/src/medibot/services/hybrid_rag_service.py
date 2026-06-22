# services/hybrid_rag_service.py

class HybridRagService:

    def __init__(
        self,
        retrieval_service,
        answer_service
    ):
        self.retrieval_service = retrieval_service
        self.answer_service = answer_service

    def answer(
        self,
        question: str,
        role: str
    ):

        top_chunks = (
            self.retrieval_service.retrieve(
                question=question,
                user_role=role,
                limit=10
            )
        )

        context = "\n\n".join([
            chunk.page_content
            for chunk in top_chunks
        ])

        answer = (
            self.answer_service.generate(
                question=question,
                context=context
            )
        )

        sources = [
            {
                "source_document":
                    chunk.metadata[
                        "source_document"
                    ],
                "section_title":
                    chunk.metadata[
                        "section_title"
                    ],
                "collection":
                    chunk.metadata[
                        "collection"
                    ]
            }
            for chunk in top_chunks
        ]

        return {
            "answer": answer,
            "sources": sources,
            "retrieval_type":
                "hybrid_rag",
            "role": role
        }