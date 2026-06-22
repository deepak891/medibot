# adapters/sql_adapter.py

from langchain_community.utilities import SQLDatabase


class SqlAdapter:

    def __init__(self, db_uri: str):
        self.db = SQLDatabase.from_uri(db_uri)

    def get_schema(self) -> str:
        return self.db.get_table_info()

    def execute(self, sql: str):
        return self.db.run(sql)