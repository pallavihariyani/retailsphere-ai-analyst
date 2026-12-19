
from app.agents.query_understanding import RetailQueryUnderstandingAgent
from app.semantic_layer.resolver import SemanticResolver
from app.agents.sql_generator import SQLGenerator
from app.database.validator import validate_sql
from app.agents.sql_runner import execute_with_correction


def test_text_to_sql_pipeline():

    question = "Show me the top 5 products by revenue"

    # 1. Understand the question
    agent = RetailQueryUnderstandingAgent()
    query = agent.run(question)

    # 2. Resolve business definitions
    resolver = SemanticResolver()
    semantic_result = resolver.resolve(query)

    # 3. Generate SQL
    generator = SQLGenerator()
    sql = generator.generate(semantic_result, question)

    assert sql is not None
    assert len(sql.strip()) > 0

    # 4. Validate SQL
    assert validate_sql(sql) is True

    # 5. Execute SQL
    result = execute_with_correction(
        question=question,
        sql=sql,
        max_corrections=2
    )

    assert result["status"] == "success"

    business_results = result["results"]

    assert business_results["status"] in ("success", "empty")

    if business_results["status"] == "success":
        assert len(business_results["data"]) > 0
