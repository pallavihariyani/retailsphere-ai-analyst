
from app.agents.graph_nodes import query_understanding_node

initial_state = {
    "question": "Show me the top 5 products by revenue"
}

result = query_understanding_node(initial_state)

print("\nNODE OUTPUT:")
print(result)
