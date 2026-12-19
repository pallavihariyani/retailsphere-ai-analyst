
from app.database.executor import get_customer_rfm
from app.agents.customer_segmentation import assign_customer_segments


if __name__ == "__main__":

    customers = get_customer_rfm()

    segmented_customers = assign_customer_segments(customers)

    print("\n========== RFM CUSTOMER SEGMENTATION ==========")

    for customer in segmented_customers:
        print("\nCustomer:", customer["customer"])
        print("Recency Score:", customer["recency_days_score"])
        print("Frequency Score:", customer["frequency_score"])
        print("Monetary Score:", customer["monetary_value_score"])
        print("RFM Score:", customer["rfm_score"])
        print("Segment:", customer["segment"])

    print("\nTEST COMPLETED")
