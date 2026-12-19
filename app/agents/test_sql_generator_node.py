from app.agents.graph_nodes import sql_generator_node

initial_state = {
    "question": "Show me the top 5 products by revenue",

    "semantic_result": {
        "metric": "revenue",
        "dimension": "product",
        "time_period": "all_time",
        "limit": 5
    }
}

result = sql_generator_node(initial_state)

print("\nNODE OUTPUT:")
print(result)