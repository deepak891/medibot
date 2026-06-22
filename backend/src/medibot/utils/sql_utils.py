# utils/sql_utils.py

import re


FORBIDDEN_SQL = {
    "DROP",
    "DELETE",
    "UPDATE",
    "INSERT",
    "ALTER",
    "TRUNCATE"
}


def clean_sql(raw_sql: str) -> str:

    sql = raw_sql.strip()

    sql = sql.replace("```sql", "")
    sql = sql.replace("```", "")
    sql = sql.replace("SQLQuery:", "")

    sql = sql.strip()

    match = re.search(
        r"(SELECT.*?;?$)",
        sql,
        re.IGNORECASE | re.DOTALL
    )

    if match:
        sql = match.group(1)

    return sql.strip()


def validate_sql(sql: str):

    upper_sql = sql.upper()
    print(f"Valid SQL: {upper_sql}")
    for keyword in FORBIDDEN_SQL:
        if keyword in upper_sql:
            raise ValueError(
                f"Forbidden SQL: {keyword}"
            )

    if not upper_sql.startswith("SELECT"):
        raise ValueError(
            "Only SELECT statements are allowed"
        )