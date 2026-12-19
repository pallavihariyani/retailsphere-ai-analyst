
from app.database.executor import get_customer_rfm

if __name__ == "__main__":

    results = get_customer_rfm()

    print("\n========== CUSTOMER RFM ANALYSIS ==========")

    for customer in results:
        print(customer)

    print("\nTEST COMPLETED")
