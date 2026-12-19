
from app.agents.query_understanding import RetailQueryUnderstandingAgent
from app.semantic_layer.resolver import SemanticResolver
import json

# Step 1: Convert natural language into structured data
agent = RetailQueryUnderstandingAgent()

query = agent.run(
    "Show me the top 5 products by revenue"
)

print("\nQUERY UNDERSTANDING OUTPUT:")
print(query.model_dump())

# Step 2: Resolve business definitions
resolver = SemanticResolver()

result = resolver.resolve(query)

print("\nSEMANTIC LAYER OUTPUT:")
print(json.dumps(result, indent=4, default=str))
