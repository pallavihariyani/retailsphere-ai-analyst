
def generate_product_recommendations(products: list) -> list:
    """
    Generate business recommendations from product profitability data.

    Each product must contain:
    product, revenue, total_cost, profit, profit_margin
    """

    if not products:
        return []

    recommendations = []

    # Find the product generating the highest absolute profit.
    most_profitable = max(
        products,
        key=lambda item: item["profit"]
    )

    recommendations.append({
        "priority": "High",
        "category": "Profitability",
        "title": "Highest Profit-Generating Product",
        "evidence": (
            f"{most_profitable['product']} generates "
            f"₹{most_profitable['profit']:,.2f} profit."
        ),
        "recommendation": (
            "Monitor this product's sales and costs to protect "
            "its contribution to overall business profit."
        )
    })

    # Find the product with the highest profit margin.
    highest_margin = max(
        products,
        key=lambda item: item["profit_margin"]
    )

    recommendations.append({
        "priority": "Medium",
        "category": "Profit Margin",
        "title": "Highest Profit Margin",
        "evidence": (
            f"{highest_margin['product']} has a profit margin "
            f"of {highest_margin['profit_margin']:.2f}%."
        ),
        "recommendation": (
            "Evaluate whether this product has potential for "
            "careful sales expansion while monitoring demand."
        )
    })

    # Identify products with profit margins below 20%.
    low_margin_products = [
        item for item in products
        if item["profit_margin"] < 20
    ]

    if low_margin_products:
        product_names = ", ".join(
            item["product"] for item in low_margin_products
        )

        recommendations.append({
            "priority": "High",
            "category": "Margin Risk",
            "title": "Products With Low Profit Margins",
            "evidence": (
                f"These products have margins below 20%: "
                f"{product_names}."
            ),
            "recommendation": (
                "Review product costs, supplier pricing and "
                "discounts to identify opportunities to improve margins."
            )
        })

    return recommendations
