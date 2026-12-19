
from app.database.executor import get_customer_analytics


if __name__ == "__main__":

    customers = get_customer_analytics()

    print("\n========== CUSTOMER ANALYTICS ==========")

    print("Total customers:", len(customers))

    for customer in customers:

        print("\nCustomer:", customer["customer"])
        print("Total Orders:", customer["total_orders"])
        print("Total Revenue:", customer["total_revenue"])
        print("Average Order Value:", customer["average_order_value"])
        print("Last Order Date:", customer["last_order_date"])

    print("\nTEST COMPLETED")
