
import re
import os
from langchain_ollama import ChatOllama
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

from app.agents.schemas import RetailQuery


class RetailQueryUnderstandingAgent:

    def __init__(self):

        provider = os.getenv("LLM_PROVIDER", "ollama")

        if provider == "groq":
            self.llm = ChatGroq(
                model=os.getenv("GROQ_MODEL", "openai/gpt-oss-120b"),
                temperature=0,
                api_key=os.getenv("GROQ_API_KEY")
            )
        else:
            self.llm = ChatOllama(
                model=os.getenv("OLLAMA_MODEL", "qwen2.5:1.5b"),
                base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434"),
                temperature=0,
                num_ctx=2048
            )

        self.structured_llm = self.llm.with_structured_output(
            RetailQuery,
            method="json_schema"
        )

        self.prompt = ChatPromptTemplate.from_messages([
            (
                "system",
                """
                You are an expert retail business analyst.

                Analyze the user's retail analytics question.

                Extract:
                1. Intent
                2. Metric
                3. Dimension
                4. Time period
                5. Result limit
                6. Ambiguity status
                7. Clarification question

                INTENT RULES:
                - Sales-related questions: sales_analysis
                - Questions about customers: customer_analysis
                - Questions about products: product_analysis
                - Questions about stock: inventory_analysis
                - If unclear: unknown

                METRIC RULES:
                - Revenue means money earned from sales.
                - Profit means earnings after product costs.
                - Orders means number of orders.
                - Quantity means number of units sold.
                - Customers means number of customers.
                - Inventory means available or reserved stock.
                - If unclear: unknown.

                AMBIGUITY RULES:

                1. If the user says only "show sales",
                   the metric is unclear.
                   Set ambiguity_detected to true.

                2. If the user says "show top customers"
                   without specifying how to rank them,
                   ask whether they mean revenue or order count.

                3. If the user asks for an unclear business metric,
                   ask a clarification question.

                4. Do not mark a question ambiguous if its
                   metric and requested analysis are clear.

                5. If ambiguity_detected is true,
                   provide a short, helpful clarification_question.

                6. If ambiguity_detected is false,
                   clarification_question must be null.

                OTHER RULES:
                - Use general when no specific dimension is requested.
                - Use unknown when intent is unclear.
                - Use a default limit of 10.
                - Never invent missing business facts.
                - Preserve the user's original question.
                - Return only information matching the schema.
                """
            ),
            (
                "human",
                "User question: {question}"
            )
        ])

    def run(self, question: str):

        chain = self.prompt | self.structured_llm

        result = chain.invoke({
            "question": question
        })

        # Preserve the original question
        result.original_question = question

        # Extract requested result limit
        limit_match = re.search(
            r"\b(?:top|first|bottom|last)\s+(\d+)\b",
            question.lower()
        )

        if limit_match:
            result.limit = min(int(limit_match.group(1)), 100)

        # Detect explicit time periods
        # Detect and normalize explicit time periods

        time_period_mapping = {
            "last 30 days": "last_30_days",
            "last 7 days": "last_7_days",
            "this month": "this_month",
            "last month": "last_month",
            "last quarter": "last_quarter",
            "this year": "this_year",
            "today": "today",
            "yesterday": "yesterday",
            "this week": "this_week",
            "last week": "last_week",
            "last year": "last_year",
            "this quarter": "this_quarter"
        }

        question_lower = question.lower()

        result.time_period = "all_time"

        for phrase, normalized_period in time_period_mapping.items():
            if phrase in question_lower:
                result.time_period = normalized_period
                break

        # Ensure clarification question exists when ambiguity is detected
        if result.ambiguity_detected and not result.clarification_question:
            result.clarification_question = (
                "Could you please provide more details "
                "about the analysis you want?"
            )

       
        # ---------------------------------
        # DETERMINISTIC AMBIGUITY RULES
        # ---------------------------------

        question_lower = question.lower()

        # Rule 1: Sales without a specific metric
        sales_terms = ["sales", "sale"]

        explicit_metrics = [
            "revenue",
            "profit",
            "orders",
            "order count",
            "quantity",
            "units sold"
        ]

        mentions_sales = any(
            term in question_lower for term in sales_terms
        )

        has_explicit_metric = any(
            metric in question_lower for metric in explicit_metrics
        )

        if mentions_sales and not has_explicit_metric:
            result.ambiguity_detected = True
            result.metric = "unknown"
            result.clarification_question = (
                "Would you like to see revenue, number of orders, "
                "or quantity of products sold?"
            )

        # Rule 2: Top customers without ranking criteria
        mentions_top_customers = (
            any(word in question_lower for word in ["top", "bottom", "highest"])
            and "customer" in question_lower
        )

        ranking_metrics = [
            "revenue",
            "profit",
            "orders",
            "order count",
            "frequency"
        ]

        has_ranking_metric = any(
            metric in question_lower for metric in ranking_metrics
        )

        if mentions_top_customers and not has_ranking_metric:
            result.ambiguity_detected = True
            result.clarification_question = (
                "Would you like to rank customers by revenue "
                "or number of orders?"
            )

        # Rule 3: Inventory default dimension
        if (
            result.intent == "inventory_analysis"
            and result.dimension == "unknown"
        ):
            result.dimension = "product"

        # Rule 4: Default clarification handling
        if result.ambiguity_detected and not result.clarification_question:
            result.clarification_question = (
                "Could you please provide more details "
                "about the analysis you want?"
            )

        if not result.ambiguity_detected:
            result.clarification_question = None

        return result
