
class SQLGenerator:

    METRICS = {
        "revenue": (
            "SUM(oi.quantity * oi.unit_price - oi.discount_amount)"
        ),
        "profit": (
            "SUM(oi.quantity * (oi.unit_price - oi.unit_cost) "
            "- oi.discount_amount)"
        ),
        "quantity": "SUM(oi.quantity)",
        "orders": "COUNT(DISTINCT o.order_id)",
        "customers": "COUNT(DISTINCT o.customer_id)"
    }

    DIMENSIONS = {
        "product": {
            "column": "p.product_name",
            "requires_items": True,
            "join": "JOIN products p ON oi.product_id = p.product_id"
        },
        "category": {
            "column": "p.category",
            "requires_items": True,
            "join": "JOIN products p ON oi.product_id = p.product_id"
        },
        "customer": {
            "column": "c.customer_name",
            "requires_items": False,
            "join": "JOIN customers c ON o.customer_id = c.customer_id"
        },
        "region": {
            "column": "c.region",
            "requires_items": False,
            "join": "JOIN customers c ON o.customer_id = c.customer_id"
        },
        "date": {
            "column": "DATE(o.order_date)",
            "requires_items": False,
            "join": None
        }
    }

    TIME_FILTERS = {
        "last_30_days": (
            "o.order_date >= CURRENT_TIMESTAMP - INTERVAL '30 days'"
        ),
        "last_7_days": (
            "o.order_date >= CURRENT_TIMESTAMP - INTERVAL '7 days'"
        ),
        "this_month": (
            "o.order_date >= date_trunc('month', CURRENT_DATE)"
        ),
        "last_month": (
            "o.order_date >= date_trunc('month', "
            "CURRENT_DATE - INTERVAL '1 month') "
            "AND o.order_date < date_trunc('month', CURRENT_DATE)"
        ),
        "last_quarter": (
            "o.order_date >= date_trunc('quarter', "
            "CURRENT_DATE - INTERVAL '3 months') "
            "AND o.order_date < date_trunc('quarter', CURRENT_DATE)"
        ),
        "this_year": (
            "o.order_date >= date_trunc('year', CURRENT_DATE)"
        )
    }

    
    def generate(self, semantic_result, question):

        metric = semantic_result["metric"]
        dimension = semantic_result["dimension"]
        time_period = semantic_result["time_period"]

        limit = max(
            1,
            min(int(semantic_result["limit"]), 100)
        )

        if metric not in self.METRICS:
            raise ValueError(f"Unsupported metric: {metric}")

        # Detect whether the user explicitly requested a breakdown.
        question_lower = question.lower()

        breakdown_indicators = [
            "product", "products",
            "category", "categories",
            "customer", "customers",
            "region", "regions",
            "by date", "by day",
            "by month", "by year",
            "per product", "per customer",
            "daily", "day-wise", "date-wise",
            "month-wise", "monthly trend",
            "trend", "over time"
        ]

        has_breakdown = any(
            term in question_lower
            for term in breakdown_indicators
        )

        # If no breakdown was requested, calculate one aggregate total.
        aggregate_only = not has_breakdown

        dimension_info = None

        if not aggregate_only:

            if dimension not in self.DIMENSIONS:
                raise ValueError(
                    f"Unsupported dimension: {dimension}"
                )

            dimension_info = self.DIMENSIONS[dimension]

        metric_expression = self.METRICS[metric]

        # Determine required joins
        requires_items = (
            metric in ["revenue", "profit", "quantity"]
            or (
                dimension_info is not None
                and dimension_info["requires_items"]
            )
        )

        joins = []

        if requires_items:
            joins.append("""
                JOIN order_items oi
                    ON o.order_id = oi.order_id
            """)

        if dimension_info and dimension_info["join"]:
            joins.append(dimension_info["join"])

        # Build SELECT
        if aggregate_only:
            select_clause = f"""
                SELECT
                    {metric_expression} AS {metric}
            """
        else:
            dimension_column = dimension_info["column"]

            select_clause = f"""
                SELECT
                    {dimension_column} AS {dimension},
                    {metric_expression} AS {metric}
            """

        query = f"""
            {select_clause}
            FROM orders o
            {" ".join(joins)}
            WHERE o.status = 'completed'
        """

        # Apply time filter
        if time_period != "all_time":

            if time_period not in self.TIME_FILTERS:
                raise ValueError(
                    f"Unsupported time period: {time_period}"
                )

            query += " AND " + self.TIME_FILTERS[time_period]

        # Group and sort only when a breakdown is requested
        if not aggregate_only:

            query += f"""
                GROUP BY {dimension_column}
                ORDER BY {metric}
            """

            if any(word in question_lower for word in [
                "bottom", "lowest", "least"
            ]):
                query += " ASC"
            else:
                query += " DESC"

            query += f" LIMIT {limit}"

        return query.strip()
