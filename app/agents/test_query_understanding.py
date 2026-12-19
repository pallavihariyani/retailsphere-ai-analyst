
from app.agents.query_understanding import RetailQueryUnderstandingAgent


def test_query_understanding():

    agent = RetailQueryUnderstandingAgent()

    test_questions = [
        "Show me sales",
        "Show top customers",
        "Show total revenue this month",
        "Show top 5 products by revenue",
        "Show available inventory"
    ]

    for question in test_questions:

        print("\n" + "=" * 60)
        print("USER QUESTION:", question)

        result = agent.run(question)

        print("\nQUERY ANALYSIS:")
        print("Intent:", result.intent)
        print("Metric:", result.metric)
        print("Dimension:", result.dimension)
        print("Time Period:", result.time_period)
        print("Limit:", result.limit)
        print("Ambiguity Detected:", result.ambiguity_detected)
        print("Clarification:", result.clarification_question)


if __name__ == "__main__":
    test_query_understanding()
