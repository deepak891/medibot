from langchain_groq import ChatGroq

from medibot.config.settings import (
    GROQ_API_KEY,
    GROQ_MODEL
)


class LLMAdapter:

    def __init__(self):

        self.llm = ChatGroq(
            api_key=GROQ_API_KEY,
            model=GROQ_MODEL,
            temperature=0,
            reasoning_format="parsed",
            max_retries=2
        )