# services/sql_rag_service.py

from langchain_classic.chains import create_sql_query_chain
from langchain_core.prompts import ChatPromptTemplate

from medibot.utils.sql_utils import (
    clean_sql,
    validate_sql
)


class SqlRagService:

    ALLOWED_ROLES = {
        "billing_executive",
        "admin"
    }

    def __init__(
        self,
        sql_adapter,
        llm_adapter
    ):

        self.sql_adapter = sql_adapter
        self.llm_adapter = llm_adapter

        self.sql_query_chain = (
            create_sql_query_chain(
                llm_adapter.llm,
                sql_adapter.db
            )
        )

    def answer(
        self,
        question: str,
        user_role: str
    ) -> str:

        self._validate_access(user_role)

        sql = self._generate_sql(question)
        print(f"[DEBUG] sql -> {sql}")
        result = self.sql_adapter.execute(sql)
        print("*"*20)
        print(f'[DEBUG] result -> {result}')
        return self._generate_answer(
            question,
            result
        )

    def _validate_access(
        self,
        role: str
    ):
        if role not in self.ALLOWED_ROLES:
            raise PermissionError(
                "Not authorized for SQL analytics"
            )

    def _generate_sql(
        self,
        question: str
    ) -> str:

        raw_sql = self.sql_query_chain.invoke({
            "question": question
        })
        print(f"Raw SQL -> {raw_sql}")
        sql = clean_sql(raw_sql)

        validate_sql(sql)

        return sql

    def _generate_answer(
        self,
        question: str,
        result
    ) -> str:

        prompt = ChatPromptTemplate.from_messages([
            (
                "system",
                """
                You are a healthcare operations assistant.
                Use the SQL result to answer the question in natural language.
                Do not repeat raw tuples or Python lists.
                Summarize the results in a business-friendly format.
                If the result contains counts, present them clearly.
                Only use information present in the SQL result.
                    """
            ),
            (
                "human",
                """
                    Question:
                    {question}
                    
                    SQL Result:
                    {result}
                    
                    Answer:
                    """
            )
        ])


        chain = prompt | self.llm_adapter.llm
        print(f'[DEBUG] chain -> {chain}')
        response = chain.invoke({
            "question": question,
            "result": result
        })
        print(f'[DEBUG] response -> {response}')
        return response.content