
from app.agents.query_understanding import RetailQueryUnderstandingAgent
from app.semantic_layer.resolver import SemanticResolver
from app.agents.sql_generator import SQLGenerator
from app.database.validator import validate_sql
from app.agents.sql_runner import execute_with_correction

question = "Show me the top 5 products by revenue"

# 1. Understand the question
agent = RetailQueryUnderstandingAgent()
query = agent.run(question)

# 2. Resolve business definitions
resolver = SemanticResolver()
semantic_result = resolver.resolve(query)

# 3. Generate SQL
generator = SQLGenerator()
sql = generator.generate(semantic_result, question)

print("\nGENERATED SQL:\n")
print(sql)

# 4. Validate SQL
validate_sql(sql)
print("\nSQL validation successful!")

# 5. Execute SQL
result = execute_with_correction(
    question=question,
    sql=sql,
    max_corrections=2
)

print("\nFINAL EXECUTION STATUS:", result["status"])

if result["status"] == "success":

    print("\nCORRECTION ATTEMPTS:",
          result["correction_attempts"])

    business_results = result["results"]

    if business_results["status"] == "empty":
        print("\n", business_results["message"])
        print("Available data:",
              business_results["available_data"])
    else:
        print("\nBUSINESS RESULTS:\n")

        for row in business_results["data"]:
            print(row)

else:
    print("\nEXECUTION ERROR:", result["message"])