from app.agents.chart_generator import generate_chart_data

sample_results = {
    "status": "success",
    "data": [
        {"product": "iPhone 16", "revenue": 148000.00},
        {"product": "Samsung Galaxy S25", "revenue": 133000.00},
        {"product": "Smart Watch", "revenue": 23500.00},
        {"product": "Office Chair", "revenue": 23500.00},
        {"product": "Wireless Headphones", "revenue": 17000.00}
    ]
}

chart = generate_chart_data(sample_results)

print("\n--- CHART DATA ---")
print(chart)