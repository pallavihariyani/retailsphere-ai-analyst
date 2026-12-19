
from decimal import Decimal


def generate_business_insights(results: dict) -> str:
    """
    Generate business insights based on SQL result dimensions.
    """

    if results.get("status") != "success":
        return "Unable to generate insights."

    rows = results.get("data", [])

    if not rows:
        return "No business data available for analysis."

    # Identify available columns
    columns = set(rows[0].keys())

    # Find the revenue column
    if "revenue" not in columns:
        return "Revenue data is not available for analysis."

    total_revenue = sum(
        Decimal(str(row["revenue"]))
        for row in rows
    )

    insights = []

    insights.append(
        f"Total revenue in returned results: ₹{total_revenue:,.2f}."
    )

    # Identify the dimension dynamically
    dimensions = [
        "product",
        "customer",
        "category",
        "date",
        "region"
    ]

    dimension = next(
        (column for column in dimensions if column in columns),
        None
    )

    if dimension:
        top_row = max(
            rows,
            key=lambda row: Decimal(str(row["revenue"]))
        )

        top_value = Decimal(str(top_row["revenue"]))

        contribution = (
            top_value / total_revenue * 100
            if total_revenue else Decimal("0")
        )

        insights.append(
            f"Highest revenue {dimension}: "
            f"{top_row[dimension]}."
        )

        insights.append(
            f"Revenue: ₹{top_value:,.2f}."
        )

        insights.append(
            f"Contribution among returned results: "
            f"{contribution:.2f}%."
        )

    # Compare the top two results
    if len(rows) >= 2 and dimension:

        sorted_rows = sorted(
            rows,
            key=lambda row: Decimal(str(row["revenue"])),
            reverse=True
        )

        first = Decimal(str(sorted_rows[0]["revenue"]))
        second = Decimal(str(sorted_rows[1]["revenue"]))

        difference = first - second

        insights.append(
            f"Revenue difference between the top two "
            f"{dimension} results: ₹{difference:,.2f}."
        )

    return "\n".join(insights)
