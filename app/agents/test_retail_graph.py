from app.agents.retail_graph import build_retail_graph

# Build the graph
app = build_retail_graph()

# Initial graph state
initial_state = {
    "question": "Show total revenue this month",
    "query_analysis": None,
    "semantic_result": None,
    "generated_sql": None,
    "execution_result": None,
    "error": None,
    "correction_attempts": 0,
    "business_insights": None,
    "visualization": None,
    "ambiguity_detected": False,
    "clarification_question": None,
}

print("\n========== RETAILSPHERE AI ANALYST ==========")

# Execute complete workflow
result = app.invoke(initial_state)

print("\n========== FINAL RESULTS ==========")

if result.get("execution_result", {}).get("status") == "clarification":

    print("\nCLARIFICATION REQUIRED:")
    print(result["execution_result"]["message"])

else:

    print("\nGenerated SQL:")
    print(result.get("generated_sql"))

    print("\nExecution Status:")
    print(result["execution_result"]["status"])

    print("\nCorrection Attempts:")
    print(result["correction_attempts"])

    print("\nBUSINESS INSIGHTS:")
    print(result.get("business_insights"))

    print("\nFINAL VISUALIZATION:")
    print(result.get("visualization"))

    business_results = result["execution_result"]["results"]

    for row in business_results["data"]:
        print(row)