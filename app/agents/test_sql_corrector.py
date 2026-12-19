from app.database.executor import execute_sql
from app.agents.sql_corrector import SQLCorrector
from app.database.validator import validate_sql

corrector = SQLCorrector()

question = "Show me the top 5 products by revenue"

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

error = 'column "p.product_nam" does not exist'

print("\nINCORRECT SQL:")
print(incorrect_sql)

corrected_sql = corrector.correct(
    question=question,
    sql=incorrect_sql,
    error=error
)

print("\nCORRECTED SQL:")
print(corrected_sql)

validate_sql(corrected_sql)

print("\nCorrected SQL validation successful!")

results = execute_sql(corrected_sql)

print("\nCORRECTED QUERY RESULTS:\n")

if results["status"] == "empty":
    print(results["message"])
else:
    for row in results["data"]:
        print(row)