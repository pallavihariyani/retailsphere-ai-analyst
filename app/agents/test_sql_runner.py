
from app.agents.sql_runner import execute_with_correction


def test_sql_error_correction():

    question = "Show me the top 5 products by revenue"

    # Deliberately introduce an incorrect column name
    incorrect_sql = """
    SELECT
        p.product_nam,
        SUM(oi.quantity * oi.unit_price - oi.discount_amount) AS revenue
    FROM orders o
    JOIN order_items oi ON o.order_id = oi.order_id
    JOIN products p ON oi.product_id = p.product_id
    WHERE o.status = 'completed'
    GROUP BY p.product_nam
    ORDER BY revenue DESC
    LIMIT 5
    """

    result = execute_with_correction(
        question=question,
        sql=incorrect_sql,
        max_corrections=2
    )

    assert result["status"] == "success"
    assert result["correction_attempts"] <= 2

    business_results = result["results"]

    assert business_results["status"] == "success"
    assert len(business_results["data"]) > 0
