from app.agents.business_insights import (
    generate_business_insights
)

sample_results = {
    "status": "success",
    "data": [
        {
            "product": "iPhone 16",
            "revenue": 148000.00
        },
        {
            "product": "Samsung Galaxy S25",
            "revenue": 133000.00
        },
        {
            "product": "Smart Watch",
            "revenue": 23500.00
        },
        {
            "product": "Office Chair",
            "revenue": 23500.00
        },
        {
            "product": "Wireless Headphones",
            "revenue": 17000.00
        }
    ]
}

insights = generate_business_insights(sample_results)

print("\n--- BUSINESS INSIGHTS ---")
print(insights)