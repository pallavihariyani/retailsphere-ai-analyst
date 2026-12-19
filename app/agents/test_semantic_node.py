from app.agents.graph_nodes import semantic_resolver_node

initial_state = {
    "question": "Show me the top 5 products by revenue",
    "query_analysis": {
        "intent": "sales_analysis",
        "metric": "revenue",
        "dimension": "product",
        "time_period": "all_time",
        "limit": 5,
        "original_question": "Show me the top 5 products by revenue"
    }
}

result = semantic_resolver_node(initial_state)

print("\nNODE OUTPUT:")
print(result)