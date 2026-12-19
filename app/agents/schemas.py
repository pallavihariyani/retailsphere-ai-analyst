
from pydantic import BaseModel, Field
from typing import Literal, Optional


class RetailQuery(BaseModel):

    intent: Literal[
        "sales_analysis",
        "customer_analysis",
        "product_analysis",
        "inventory_analysis",
        "unknown"
    ]

    metric: Literal[
        "revenue",
        "profit",
        "quantity",
        "orders",
        "customers",
        "inventory",
        "unknown"
    ]

    dimension: Literal[
        "product",
        "category",
        "customer",
        "region",
        "date",
        "general",
        "unknown"
    ]

    time_period: str = Field(
        description="Requested time period"
    )

    limit: int = Field(
        default=10,
        ge=1,
        le=100,
        description="Maximum number of records"
    )

    original_question: str

    # New ambiguity detection fields
    ambiguity_detected: bool = Field(
        default=False,
        description="True when the user's question is ambiguous"
    )

    clarification_question: Optional[str] = Field(
        default=None,
        description="Question to ask the user when clarification is needed"
    )
