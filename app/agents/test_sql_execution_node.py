from app.agents.graph_nodes import sql_execution_node

initial_state = {
    "question": "Show me the top 5 products by revenue",

    "generated_sql": """
        SELECT
            p.product_name AS product,
            SUM(
                oi.quantity * oi.unit_price
                - oi.discount_amount
            ) AS revenue
        FROM orders o
        JOIN order_items oi
            ON o.order_id = oi.order_id
        JOIN products p
            ON oi.product_id = p.product_id
        WHERE o.status = 'completed'
        GROUP BY p.product_name
        ORDER BY revenue DESC
        LIMIT 5
    """
}

result = sql_execution_node(initial_state)

print("\nNODE OUTPUT:")
print(result)