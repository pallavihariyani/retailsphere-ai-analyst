from app.agents.query_understanding import (
    RetailQueryUnderstandingAgent
)

from app.semantic_layer.resolver import SemanticResolver


def main():

    print("\n===== RetailSphere AI Analyst =====")

    agent = RetailQueryUnderstandingAgent()
    resolver = SemanticResolver()

    question = input("\nAsk your retail business question: ")

    # Step 1: Understand the question
    query = agent.run(question)

    print("\n===== Query Understanding =====")
    print(query.model_dump_json(indent=4))

    # Step 2: Resolve business definitions
    semantic_result = resolver.resolve(query)

    print("\n===== Semantic Layer Result =====")

    import json
    print(json.dumps(semantic_result, indent=4))


if __name__ == "__main__":
    main()
