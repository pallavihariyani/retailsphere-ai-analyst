
from app.database.executor import get_product_profitability

from app.agents.business_recommendations import (
    generate_product_recommendations
)


if __name__ == "__main__":

    products = get_product_profitability()

    recommendations = generate_product_recommendations(
        products
    )

    print("\n========== BUSINESS RECOMMENDATIONS ==========")

    for index, item in enumerate(recommendations, start=1):

        print(f"\nRecommendation {index}")
        print("Priority:", item["priority"])
        print("Category:", item["category"])
        print("Title:", item["title"])
        print("Evidence:", item["evidence"])
        print("Action:", item["recommendation"])

    print("\nTEST COMPLETED")
