
def generate_chart_data(results: dict) -> dict:
    """
    Prepare SQL results for KPI or chart visualization.
    """

    if results.get("status") != "success":
        return {
            "status": "unavailable",
            "message": "No chart data available."
        }

    rows = results.get("data", [])

    if not rows:
        return {
            "status": "unavailable",
            "message": "No records available for visualization."
        }

    columns = list(rows[0].keys())

    # Identify numeric columns, including Decimal values
    numeric_columns = [
        column
        for column in columns
        if isinstance(rows[0][column], (int, float))
        or rows[0][column].__class__.__name__ == "Decimal"
    ]

    categorical_columns = [
        column
        for column in columns
        if column not in numeric_columns
    ]

    if not numeric_columns:
        return {
            "status": "unavailable",
            "message": "No numeric metric available."
        }

    y_column = numeric_columns[0]

    # CASE 1: Aggregate result / KPI
    if not categorical_columns:
        return {
            "status": "success",
            "chart_type": "kpi",
            "title": f"Total {y_column.title()}",
            "metric": y_column,
            "value": float(rows[0][y_column])
        }

    # CASE 2: Category-based chart
    x_column = categorical_columns[0]

    return {
        "status": "success",
        "chart_type": "bar",
        "title": f"{y_column.title()} by {x_column.title()}",
        "x_column": x_column,
        "y_column": y_column,
        "data": [
            {
                x_column: str(row[x_column]),
                y_column: float(row[y_column])
            }
            for row in rows
        ]
    }
