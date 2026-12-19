from app.agents.business_insights import (
    generate_business_insights
)
from app.agents.query_understanding import (
    RetailQueryUnderstandingAgent
)
from app.agents.chart_generator import generate_chart_data

from app.agents.business_recommendations import (
    generate_product_recommendations
)

from app.database.executor import get_product_profitability

from app.agents.schemas import RetailQuery
from app.semantic_layer.resolver import SemanticResolver

from app.agents.sql_generator import SQLGenerator

from app.agents.sql_runner import execute_with_correction
# Initialize the Query Understanding Agent
query_agent = RetailQueryUnderstandingAgent()


def query_understanding_node(state: dict) -> dict:
    """
    Understand the user's retail analytics question.
    """

    question = state["question"]

    print("\n--- QUERY UNDERSTANDING NODE ---")

    # Analyze the user's question
    result = query_agent.run(question)

    # Convert Pydantic object into dictionary
    query_analysis = result.model_dump()

    print("\nQUERY ANALYSIS:")
    print(query_analysis)

    # Return updated state
    return {
        "query_analysis": query_analysis
    }

def clarification_node(state: dict) -> dict:
    """
    Return a clarification question when the user's
    request is ambiguous.
    """

    print("\n--- CLARIFICATION NODE ---")

    query_analysis = state.get("query_analysis", {})

    question = query_analysis.get(
        "clarification_question",
        state.get("clarification_question")
    )

    print("Clarification needed:", question)

    return {
        "execution_result": {
            "status": "clarification",
            "message": question
        }
    }

# Initialize Semantic Resolver
semantic_resolver = SemanticResolver()



def semantic_resolver_node(state: dict) -> dict:
    """
    Resolve business metrics, dimensions,
    and database relationships.
    """

    print("\n--- SEMANTIC RESOLVER NODE ---")

    # Convert dictionary into Pydantic object
    query = RetailQuery(**state["query_analysis"])

    # Resolve the business meaning
    result = semantic_resolver.resolve(query)

    print("\nSEMANTIC RESULT:")
    print(result)

    return {
        "semantic_result": result
    }


# Initialize SQL Generator
sql_generator = SQLGenerator()


def sql_generator_node(state: dict) -> dict:
    """
    Generate SQL using semantic definitions.
    """

    print("\n--- SQL GENERATOR NODE ---")

    sql = sql_generator.generate(
        semantic_result=state["semantic_result"],
        question=state["question"]
    )

    print("\nGENERATED SQL:")
    print(sql)

    return {
        "generated_sql": sql
    }



def sql_execution_node(state: dict) -> dict:
    """
    Validate and execute generated SQL.
    """

    print("\n--- SQL EXECUTION NODE ---")

    result = execute_with_correction(
        question=state["question"],
        sql=state["generated_sql"],
        max_corrections=2
    )

    print("\nEXECUTION RESULT:")
    print(result)

    return {
        "execution_result": result,
        "correction_attempts": result.get(
            "correction_attempts", 0
        ),
        "error": (
            result.get("message")
            if result["status"] == "error"
            else None
        )
    }
def business_insights_node(state: dict) -> dict:
    """
    Generate business insights from SQL results.
    """

    print("\n--- BUSINESS INSIGHTS NODE ---")

    execution_result = state["execution_result"]

    if execution_result["status"] != "success":
        insights = "Unable to generate business insights."
    else:
        business_results = execution_result["results"]

        insights = generate_business_insights(
            business_results
        )

    print("\nBUSINESS INSIGHTS:")
    print(insights)

    return {
        "business_insights": insights
    }

def chart_generation_node(state: dict) -> dict:
    """
    Generate chart data from SQL execution results.
    """

    print("\n--- CHART GENERATION NODE ---")

    execution_result = state["execution_result"]

    if execution_result["status"] != "success":
        chart = {
            "status": "unavailable",
            "message": "SQL execution failed."
        }
    else:
        business_results = execution_result["results"]
        chart = generate_chart_data(business_results)

    print("\nCHART DATA:")
    print(chart)

    return {
        "visualization": chart
    }


def business_recommendations_node(state: dict) -> dict:
    print("\n--- BUSINESS RECOMMENDATIONS NODE ---")

    try:
        # Fetch product profitability from PostgreSQL
        products = get_product_profitability()

        # Generate business recommendations
        recommendations = generate_product_recommendations(
            products
        )

        print("\nBUSINESS RECOMMENDATIONS:")
        for recommendation in recommendations:
            print(recommendation)

        return {
            "business_recommendations": recommendations
        }

    except Exception as error:
        print(f"Recommendation generation failed: {error}")

        return {
            "business_recommendations": []
        }
