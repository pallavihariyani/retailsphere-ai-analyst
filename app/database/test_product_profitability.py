
from app.database.executor import get_product_profitability

if __name__ == "__main__":

    results = get_product_profitability()

    print("\n========== PRODUCT PROFITABILITY ==========")

    for product in results:
        print(product)
