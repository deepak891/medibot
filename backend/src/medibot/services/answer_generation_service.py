from langchain_core.prompts import ChatPromptTemplate

class AnswerGenerationService:

    def __init__(self, llm_adapter):
        self.llm = llm_adapter.llm

        self.prompt = ChatPromptTemplate.from_messages([
            (
                "system",
                """
                You are a healthcare assistant.
                
                Use only the provided context.
                """
            ),
            (
                "human",
                """
                Context:
                {context}
                
                Question:
                {question}
                
                Answer:
                """
            )
        ])

    def generate(
        self,
        question: str,
        context: str
    ) -> str:

        chain = self.prompt | self.llm

        response = chain.invoke({
            "context": context,
            "question": question
        })

        return response.content