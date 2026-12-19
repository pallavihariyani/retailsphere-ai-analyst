
from sqlalchemy import text
from app.database.connection import engine
from app.database.validator import validate_sql



def execute_sql(query: str):
    # Validate SQL before execution
    validate_sql(query)

    MAX_ROWS = 500

    with engine.connect() as connection:
        result = connection.execute(text(query))

        # Fetch at most 501 rows to detect whether the limit was exceeded
        rows = [
            dict(row._mapping)
            for row in result.fetchmany(MAX_ROWS + 1)
        ]

        if len(rows) > MAX_ROWS:
            return {
                "status": "error",
                "message": f"Query returned more than {MAX_ROWS} rows. Please narrow your query.",
                "data": []
            }

        if not rows:
            date_result = connection.execute(
                text("""
                    SELECT
                        MIN(order_date) AS earliest_order,
                        MAX(order_date) AS latest_order
                    FROM orders
                """)
            )

            date_info = date_result.fetchone()

            return {
                "status": "empty",
                "message": "No records found for the requested query.",
                "available_data": {
                    "earliest_order": str(date_info.earliest_order),
                    "latest_order": str(date_info.latest_order)
                },
                "data": []
            }

    return {
        "status": "success",
        "data": rows
    }



if __name__ == "__main__":
    query = """
    SELECT *
    FROM products
    CROSS JOIN customers
    """
    

    results = execute_sql(query)
    print(results)



def get_dashboard_kpis(period="all_time"):
    """
    Calculate retail KPIs for a selected time period.
    """

    date_conditions = {
        "all_time": "",
        "this_month": """
            AND o.order_date >= DATE_TRUNC('month', CURRENT_DATE)
            AND o.order_date < DATE_TRUNC('month', CURRENT_DATE)
                + INTERVAL '1 month'
        """,
        "last_30_days": """
            AND o.order_date >= CURRENT_DATE - INTERVAL '30 days'
        """,
        "this_year": """
            AND o.order_date >= DATE_TRUNC('year', CURRENT_DATE)
            AND o.order_date < DATE_TRUNC('year', CURRENT_DATE)
                + INTERVAL '1 year'
        """
    }

    if period not in date_conditions:
        raise ValueError("Unsupported date period.")

    query = f"""
        SELECT
            COALESCE(
                SUM(oi.quantity * oi.unit_price - oi.discount_amount),
                0
            ) AS total_revenue,

            COALESCE(
                SUM(
                    oi.quantity * (oi.unit_price - oi.unit_cost)
                    - oi.discount_amount
                ),
                0
            ) AS total_profit,

            COUNT(DISTINCT o.order_id) AS total_orders,

            COUNT(DISTINCT o.customer_id) AS total_customers

        FROM orders o
        JOIN order_items oi
            ON o.order_id = oi.order_id

        WHERE o.status = 'completed'
        {date_conditions[period]};
    """

    with engine.connect() as connection:
        result = connection.execute(text(query))
        row = result.fetchone()
        return dict(row._mapping)


def get_monthly_revenue_trend():
    """
    Calculate monthly revenue and profit trends.
    """

    query = """
        SELECT
            DATE_TRUNC('month', o.order_date) AS month,

            SUM(
                oi.quantity * oi.unit_price - oi.discount_amount
            ) AS revenue,

            SUM(
                oi.quantity * (oi.unit_price - oi.unit_cost)
                - oi.discount_amount
            ) AS profit

        FROM orders o

        JOIN order_items oi
            ON o.order_id = oi.order_id

        WHERE o.status = 'completed'

        GROUP BY DATE_TRUNC('month', o.order_date)

        ORDER BY month;
    """

    with engine.connect() as connection:
        result = connection.execute(text(query))
        rows = [dict(row._mapping) for row in result.fetchall()]

        return [
            {
                "month": row["month"].strftime("%b %Y"),
                "revenue": float(row["revenue"]),
                "profit": float(row["profit"])
            }
            for row in rows
        ]


def get_product_profitability():
    """
    Calculate product-wise revenue, cost, profit and margin.
    """

    query = """
        SELECT
            p.product_name AS product,

            SUM(
                oi.quantity * oi.unit_price - oi.discount_amount
            ) AS revenue,

            SUM(
                oi.quantity * oi.unit_cost
            ) AS total_cost,

            SUM(
                oi.quantity * (oi.unit_price - oi.unit_cost)
                - oi.discount_amount
            ) AS profit,

            ROUND(
                (
                    SUM(
                        oi.quantity * (oi.unit_price - oi.unit_cost)
                        - oi.discount_amount
                    )
                    /
                    NULLIF(
                        SUM(
                            oi.quantity * oi.unit_price
                            - oi.discount_amount
                        ),
                        0
                    )
                ) * 100,
                2
            ) AS profit_margin

        FROM orders o

        JOIN order_items oi
            ON o.order_id = oi.order_id

        JOIN products p
            ON oi.product_id = p.product_id

        WHERE o.status = 'completed'

        GROUP BY p.product_name

        ORDER BY profit DESC;
    """

    with engine.connect() as connection:
        result = connection.execute(text(query))
        rows = [dict(row._mapping) for row in result.fetchall()]

        return [
            {
                "product": row["product"],
                "revenue": float(row["revenue"]),
                "total_cost": float(row["total_cost"]),
                "profit": float(row["profit"]),
                "profit_margin": float(row["profit_margin"])
            }
            for row in rows
        ]


def get_customer_analytics():

    query = """
        SELECT
            c.customer_name AS customer,

            COUNT(DISTINCT o.order_id) AS total_orders,

            SUM(
                oi.quantity * oi.unit_price
                - oi.discount_amount
            ) AS total_revenue,

            ROUND(
                SUM(
                    oi.quantity * oi.unit_price
                    - oi.discount_amount
                )
                / NULLIF(COUNT(DISTINCT o.order_id), 0),
                2
            ) AS average_order_value,

            MAX(o.order_date) AS last_order_date

        FROM customers c

        JOIN orders o
            ON c.customer_id = o.customer_id

        JOIN order_items oi
            ON o.order_id = oi.order_id

        WHERE o.status = 'completed'

        GROUP BY c.customer_id, c.customer_name

        ORDER BY total_revenue DESC;
    """

    with engine.connect() as connection:

        result = connection.execute(text(query))

        rows = [
            dict(row._mapping)
            for row in result.fetchall()
        ]

        return [
            {
                "customer": row["customer"],
                "total_orders": int(row["total_orders"]),
                "total_revenue": float(row["total_revenue"]),
                "average_order_value": float(row["average_order_value"]),
                "last_order_date": str(row["last_order_date"])
            }
            for row in rows
        ]


def get_customer_rfm():

    query = """
        SELECT
            c.customer_id,
            c.customer_name AS customer,

            CURRENT_DATE - MAX(o.order_date::date)
                AS recency_days,

            COUNT(DISTINCT o.order_id)
                AS frequency,

            SUM(
                oi.quantity * oi.unit_price - oi.discount_amount
            ) AS monetary_value

        FROM customers c

        JOIN orders o
            ON c.customer_id = o.customer_id

        JOIN order_items oi
            ON o.order_id = oi.order_id

        WHERE o.status = 'completed'

        GROUP BY
            c.customer_id,
            c.customer_name

        ORDER BY monetary_value DESC;
    """

    with engine.connect() as connection:
        result = connection.execute(text(query))
        rows = [dict(row._mapping) for row in result.fetchall()]

        return [
            {
                "customer_id": row["customer_id"],
                "customer": row["customer"],
                "recency_days": int(row["recency_days"]),
                "frequency": int(row["frequency"]),
                "monetary_value": float(row["monetary_value"])
            }
            for row in rows
        ]

def get_inventory_overview():
    query = """
        SELECT
            p.product_id,
            p.product_name AS product,
            p.category,
            COALESCE(SUM(i.available_quantity), 0) AS available_stock,
            COALESCE(SUM(i.reserved_quantity), 0) AS reserved_stock,
            COALESCE(SUM(i.available_quantity), 0)
                + COALESCE(SUM(i.reserved_quantity), 0) AS total_stock,
            CASE
                WHEN COALESCE(SUM(i.available_quantity), 0) = 0
                    THEN 'Out of Stock'
                WHEN COALESCE(SUM(i.available_quantity), 0) <= 5
                    THEN 'Low Stock'
                ELSE 'Healthy Stock'
            END AS stock_status
        FROM products p
        LEFT JOIN inventory i
            ON p.product_id = i.product_id
        GROUP BY p.product_id, p.product_name, p.category
        ORDER BY available_stock ASC, p.product_name;
    """

    with engine.connect() as connection:
        result = connection.execute(text(query))
        rows = [dict(row._mapping) for row in result.fetchall()]

    return {
        "status": "success",
        "data": rows
    }