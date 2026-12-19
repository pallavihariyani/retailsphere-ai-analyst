
from typing import TypedDict, Optional


class RetailAgentState(TypedDict):

    # User input
    question: str

    # Query understanding
    query_analysis: Optional[dict]

    # Semantic layer output
    semantic_result: Optional[dict]

    # Generated SQL
    generated_sql: Optional[str]

    # Execution output
    execution_result: Optional[dict]

    # Error tracking
    error: Optional[str]

    # Retry tracking
    correction_attempts: int

    # Business insights
    business_insights: Optional[str]

    # Visualization data
    visualization: Optional[dict]

    # AI Business Recommendations
    business_recommendations: Optional[list[dict]]

    # New: Ambiguity handling
    ambiguity_detected: bool

    # New: Clarification question
    clarification_question: Optional[str]
