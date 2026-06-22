from medibot.adapters.llm_adapter import LLMAdapter

from medibot.adapters.sqlite_adapter import SqlAdapter
from medibot.services.sql_rag_service import SqlRagService


sql_adapter = SqlAdapter(
    "sqlite:///data/db/mediassist.db"
)

llm_adapter = LLMAdapter()

sql_rag_service = SqlRagService(
    sql_adapter,
    llm_adapter
)

answer = sql_rag_service.answer(
    question="How many tickets are in each category?",
    user_role="admin"
)
print("*" * 100)
print(answer)
print("*" * 100)