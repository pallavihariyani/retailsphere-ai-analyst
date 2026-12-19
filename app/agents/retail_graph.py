from langgraph.graph import StateGraph, START, END

from app.agents.graph_state import RetailAgentState

from app.agents.graph_nodes import (
    query_understanding_node,
    semantic_resolver_node,
    sql_generator_node,
    sql_execution_node,
    business_insights_node,
    chart_generation_node, 
    business_recommendations_node,
    clarification_node
)

def route_after_query_understanding(state: RetailAgentState):
    """
    Decide whether clarification is required.
    """

    query_analysis = state.get("query_analysis") or {}

    ambiguity = query_analysis.get(
        "ambiguity_detected",
        state.get("ambiguity_detected", False)
    )

    print("\n--- ROUTING DECISION ---")
    print("Ambiguity:", ambiguity)

    if ambiguity:
        print("Routing to clarification node")
        return "clarification"

    print("Routing to semantic resolver")
    return "semantic_resolver"

def build_retail_graph():

    # Create graph
    workflow = StateGraph(RetailAgentState)

    # Register nodes
    workflow.add_node(
        "query_understanding",
        query_understanding_node
    )

    workflow.add_node(
        "semantic_resolver",
        semantic_resolver_node
    )

    workflow.add_node(
        "sql_generator",
        sql_generator_node
    )

    workflow.add_node(
        "sql_execution",
        sql_execution_node
    )

    workflow.add_node(
    "business_insights",
    business_insights_node
    )

    workflow.add_node("chart_generation", chart_generation_node)

    workflow.add_node(
    "business_recommendations",
    business_recommendations_node
    )

    workflow.add_node(
    "clarification",
    clarification_node
    )

    # Connect nodes
    workflow.add_edge(
        START,
        "query_understanding"
    )

    workflow.add_conditional_edges(
        "query_understanding",
        route_after_query_understanding,
            {
                "clarification": "clarification",
                "semantic_resolver": "semantic_resolver"
            }
    )
    

    workflow.add_edge(
        "semantic_resolver",
        "sql_generator"
    )

    workflow.add_edge(
        "sql_generator",
        "sql_execution"
    )

    workflow.add_edge(
    "sql_execution",
    "business_insights"
    )

    workflow.add_edge("business_insights", "chart_generation")
    workflow.add_edge(
    "chart_generation",
    "business_recommendations"
    )

    workflow.add_edge(
    "business_recommendations",
    END
    )

    workflow.add_edge(
    "clarification",
    END
    )
    workflow.add_edge("clarification", END)
    # Compile graph
    return workflow.compile()