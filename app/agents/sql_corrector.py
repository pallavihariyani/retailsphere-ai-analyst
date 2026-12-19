
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate


class SQLCorrector:

    def __init__(self):
        self.llm = ChatOllama(
            model="qwen2.5:1.5b",
            temperature=0,
            num_ctx=2048
        )

        self.prompt = ChatPromptTemplate.from_messages([
            ("system", """
            You are an expert PostgreSQL SQL developer.

            Correct the SQL query using the supplied database error.

            Rules:
            - Return only corrected SQL.
            - Generate only SELECT queries.
            - Use only these tables:
              customers, products, orders,
              order_items, payments, inventory.
            - Do not invent table or column names.
            - Preserve the original business question.
            - Do not explain the correction.
            """),
            ("human", """
            Business question:
            {question}

            Incorrect SQL:
            {sql}

            Database error:
            {error}
            """)
        ])

    def correct(self, question: str, sql: str, error: str):

        chain = self.prompt | self.llm

        response = chain.invoke({
            "question": question,
            "sql": sql,
            "error": error
        })

        corrected_sql = response.content.strip()

        corrected_sql = corrected_sql.replace(
            "```sql", ""
        ).replace("```", "").strip()

        return corrected_sql
