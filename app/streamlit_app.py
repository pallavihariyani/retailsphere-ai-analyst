import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st
import plotly.express as px
import pandas as pd
import requests
import os

if "DATABASE_URL" in st.secrets:
    os.environ["DATABASE_URL"] = st.secrets["DATABASE_URL"]

if "API_BASE_URL" in st.secrets:
    os.environ["API_BASE_URL"] = st.secrets["API_BASE_URL"]
    
from app.database.executor import (
    get_dashboard_kpis,
    get_monthly_revenue_trend,
    get_product_profitability,
    get_customer_analytics,
    get_customer_rfm,
    get_inventory_overview
)

from app.agents.customer_segmentation import (
    assign_customer_segments
)

# ---------------------------------
# PAGE CONFIGURATION
# ---------------------------------
st.set_page_config(
    page_title="RetailSphere AI Analyst",
    page_icon="📊",
    layout="wide",
)

# ---------------------------------
# DASHBOARD HEADER
# ---------------------------------
st.title("📊 RetailSphere AI Analyst")
st.caption(
    "AI-powered retail analytics using Natural Language, "
    "LangGraph, SQL and Generative AI."
)
st.divider()


# ---------------------------------
# BUSINESS KPI DASHBOARD
# ---------------------------------
st.subheader("Business Overview")

period_options = {
    "All Time": "all_time",
    "This Month": "this_month",
    "Last 30 Days": "last_30_days",
    "This Year": "this_year",
}

selected_period = st.selectbox(
    "Select Date Period",
    options=list(period_options.keys()),
)

try:
    kpis = get_dashboard_kpis(period=period_options[selected_period])
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Revenue", f"₹{float(kpis['total_revenue']):,.0f}")
    col2.metric("Total Profit", f"₹{float(kpis['total_profit']):,.0f}")
    col3.metric("Total Orders", f"{kpis['total_orders']:,}")
    col4.metric("Total Customers", f"{kpis['total_customers']:,}")

except Exception as error:
    st.error(f"Unable to load dashboard KPIs: {error}")

st.divider()


# ---------------------------------
# USER QUESTION
# ---------------------------------
question = st.text_input(
    "Ask your retail business question",
    placeholder="Example: Show me the top 5 products by revenue",
)
run_analysis = st.button("Analyze", type="primary")

# ---------------------------------
# RUN ANALYSIS
# ---------------------------------
if run_analysis:
    if not question.strip():
        st.warning("Please enter a business question.")
    else:
        initial_state = {
            "question": question,
            "query_analysis": None,
            "semantic_result": None,
            "generated_sql": None,
            "execution_result": None,
            "error": None,
            "correction_attempts": 0,
            "business_insights": None,
            "visualization": None,
            "business_recommendations": None,
        }

        with st.spinner("Analyzing your business question..."):
            try:
                API_BASE_URL = os.getenv(
                    "API_BASE_URL",
                    "http://127.0.0.1:8000"
                )

                response = requests.post(
                    f"{API_BASE_URL}/ask",
                    json={"question": question},
                    timeout=180
                )

                response.raise_for_status()

                result = response.json()
                st.success("Analysis completed successfully!")

                # Business insights
                st.subheader("💡 Business Insights")
                st.write(result.get("business_insights"))

                # Business recommendations
                st.divider()
                st.subheader("💡 AI Business Recommendations")
                recommendations = result.get("business_recommendations") or []

                if recommendations:
                    for item in recommendations:
                        with st.container(border=True):
                            st.markdown(f"### {item['title']}")
                            if item["priority"] == "High":
                                st.error(f"Priority: {item['priority']}")
                            else:
                                st.info(f"Priority: {item['priority']}")
                            st.caption(f"Category: {item['category']}")
                            st.write("**Evidence:**")
                            st.write(item["evidence"])
                            st.write("**Recommended Action:**")
                            st.write(item["recommendation"])
                else:
                    st.info("No business recommendations available.")

                # Generated SQL
                with st.expander("View Generated SQL"):
                    st.code(result.get("generated_sql") or "", language="sql")

                # Execution status and results
                execution = result.get("execution_result") or {}
                if execution.get("status") == "success":
                    st.subheader("Execution Details")
                    st.metric(
                        "SQL Correction Attempts",
                        execution.get("correction_attempts", 0),
                    )

                    business_results = execution.get("results") or {}
                    if business_results.get("status") == "success":
                        rows = business_results.get("data", [])
                        if rows:
                            st.subheader("Business Results")
                            st.dataframe(rows, width="stretch")
                    else:
                        st.warning(business_results.get("message", "No result data returned."))

                    
                    
                    # Visualization
                    visualization = result.get("visualization") or {}

                    if visualization.get("status") == "success":

                        st.subheader("📈 Data Visualization")

                        if visualization.get("chart_type") == "kpi":

                            metric_name = visualization["metric"]
                            metric_value = visualization["value"]

                            if metric_name in ["revenue", "profit"]:
                                display_value = f"₹{metric_value:,.2f}"
                            else:
                                display_value = f"{metric_value:,.2f}"

                            st.metric(
                                label=visualization["title"],
                                value=display_value
                            )

                        elif visualization.get("chart_type") == "bar":

                            chart = px.bar(
                                visualization["data"],
                                x=visualization["x_column"],
                                y=visualization["y_column"],
                                title=visualization["title"],
                                text=visualization["y_column"]
                            )

                            chart.update_layout(
                                xaxis_title=visualization["x_column"].title(),
                                yaxis_title=visualization["y_column"].title()
                            )

                            st.plotly_chart(chart, width="stretch")

                        else:
                            st.info("No supported visualization available.")

                    elif visualization.get("status") == "unavailable":
                        st.info(visualization.get("message", "No visualization available."))

            except Exception as error:
                st.error(f"Analysis failed: {error}")               

# ---------------------------------
# MONTHLY REVENUE TREND
# ---------------------------------
st.subheader("Monthly Revenue & Profit Trend")

try:
    monthly_data = get_monthly_revenue_trend()

    if monthly_data:
        monthly_df = pd.DataFrame(monthly_data)

        trend_chart = px.line(
            monthly_df,
            x="month",
            y=["revenue", "profit"],
            markers=True,
            title="Monthly Revenue vs Profit",
        )
        trend_chart.update_layout(
            xaxis_title="Month",
            yaxis_title="Amount (₹)",
            legend_title="Business Metrics",
            hovermode="x unified",
        )
        st.plotly_chart(trend_chart, width="stretch")
        st.dataframe(monthly_df, width="stretch", hide_index=True)
    else:
        st.info("No monthly sales data available.")

except Exception as error:
    st.error(f"Unable to load monthly trend: {error}")


# ---------------------------------
# PRODUCT PROFITABILITY ANALYSIS
# ---------------------------------
st.divider()
st.subheader("Product Profitability Analysis")

try:
    profitability_data = get_product_profitability()

    if profitability_data:
        profit_df = pd.DataFrame(profitability_data)
        st.markdown("### Product-wise Performance")
        st.dataframe(
            profit_df,
            width="stretch",
            hide_index=True,
            column_config={
                "product": "Product",
                "revenue": st.column_config.NumberColumn("Revenue", format="₹%.2f"),
                "total_cost": st.column_config.NumberColumn("Total Cost", format="₹%.2f"),
                "profit": st.column_config.NumberColumn("Profit", format="₹%.2f"),
                "profit_margin": st.column_config.NumberColumn("Profit Margin", format="%.2f%%"),
            },
        )

        st.markdown("### Profit by Product")
        profit_chart = px.bar(
            profit_df,
            x="product",
            y="profit",
            color="profit_margin",
            text="profit",
            title="Product-wise Profit Comparison",
            color_continuous_scale="Blues",
        )
        profit_chart.update_layout(
            xaxis_title="Product",
            yaxis_title="Profit (₹)",
            xaxis_tickangle=-30,
        )
        st.plotly_chart(profit_chart, width="stretch")
    else:
        st.info("No product profitability data available.")

except Exception as error:
    st.error(f"Unable to load product profitability: {error}")


# ---------------------------------
# CUSTOMER ANALYTICS
# ---------------------------------
st.divider()
st.subheader("👥 Customer Analytics")

try:
    customer_data = get_customer_analytics()

    if customer_data:
        # Keep the original data for calculations and charting.
        customer_df = pd.DataFrame(customer_data)

        repeat_customers = sum(
            1 for customer in customer_data
            if customer["total_orders"] > 1
        )

        col1, col2 = st.columns(2)
        col1.metric("Customers with Completed Orders", len(customer_data))
        col2.metric("Repeat Customers", repeat_customers)

        # Create a display-only copy so formatting does not affect chart values.
        customer_display_df = customer_df.rename(columns={
            "customer": "Customer",
            "total_orders": "Total Orders",
            "total_revenue": "Total Revenue (₹)",
            "average_order_value": "Average Order Value (₹)",
            "last_order_date": "Last Order Date",
        }).copy()

        customer_display_df["Total Revenue (₹)"] = customer_display_df[
            "Total Revenue (₹)"
        ].map(lambda value: f"₹{value:,.2f}")

        customer_display_df["Average Order Value (₹)"] = customer_display_df[
            "Average Order Value (₹)"
        ].map(lambda value: f"₹{value:,.2f}")

        customer_display_df["Last Order Date"] = pd.to_datetime(
            customer_display_df["Last Order Date"]
        ).dt.strftime("%d %b %Y")

        st.subheader("Customer-wise Performance")
        st.dataframe(customer_display_df, width="stretch", hide_index=True)

        customer_chart = px.bar(
            customer_df,
            x="customer",
            y="total_revenue",
            title="Revenue by Customer",
            text="total_revenue",
        )
        customer_chart.update_layout(
            xaxis_title="Customer",
            yaxis_title="Revenue (₹)",
            xaxis_tickangle=-30,
        )
        st.plotly_chart(customer_chart, width="stretch")
    else:
        st.info("No customer data available.")

except Exception as error:
    st.error(f"Unable to load customer analytics: {error}")




# ---------------------------------
# INVENTORY ANALYTICS
# ---------------------------------

st.divider()
st.subheader("📦 Inventory Analytics")

try:
    inventory_data = get_inventory_overview()

    if inventory_data["status"] == "success" and inventory_data["data"]:

        inventory_df = pd.DataFrame(inventory_data["data"])

        # Inventory KPIs
        total_products = len(inventory_df)
        total_available = int(inventory_df["available_stock"].sum())
        total_reserved = int(inventory_df["reserved_stock"].sum())
        low_stock = int(
            (inventory_df["stock_status"] == "Low Stock").sum()
        )
        out_of_stock = int(
            (inventory_df["stock_status"] == "Out of Stock").sum()
        )

        col1, col2, col3, col4, col5 = st.columns(5)

        col1.metric("Total Products", total_products)
        col2.metric("Available Units", total_available)
        col3.metric("Reserved Units", total_reserved)
        col4.metric("Low Stock", low_stock)
        col5.metric("Out of Stock", out_of_stock)

        # Stock distribution chart
        st.subheader("Stock Availability by Product")

        stock_chart = px.bar(
            inventory_df,
            x="product",
            y=["available_stock", "reserved_stock"],
            title="Available vs Reserved Stock",
            barmode="stack",
            labels={
                "product": "Product",
                "value": "Units",
                "variable": "Stock Type"
            }
        )

        st.plotly_chart(stock_chart, width="stretch")

        # Inventory table
        st.subheader("Inventory Details")

        display_inventory = inventory_df[
            [
                "product",
                "category",
                "available_stock",
                "reserved_stock",
                "total_stock",
                "stock_status"
            ]
        ].rename(columns={
            "product": "Product",
            "category": "Category",
            "available_stock": "Available Stock",
            "reserved_stock": "Reserved Stock",
            "total_stock": "Total Stock",
            "stock_status": "Stock Status"
        })

        st.dataframe(
            display_inventory,
            width="stretch",
            hide_index=True
        )

    else:
        st.info("No inventory data available.")

except Exception as error:
    st.error(f"Unable to load inventory analytics: {error}")

# ---------------------------------
# CUSTOMER SEGMENTATION (RFM)
# ---------------------------------

st.divider()

st.subheader("🎯 Customer Segmentation")

try:

    rfm_data = get_customer_rfm()

    segmented_customers = assign_customer_segments(rfm_data)

    if segmented_customers:

        rfm_df = pd.DataFrame(segmented_customers)

        # Segment summary
        segment_counts = (
            rfm_df["segment"]
            .value_counts()
            .reset_index()
        )

        segment_counts.columns = ["Segment", "Customers"]

        col1, col2 = st.columns(2)

        col1.metric(
            "Total Segmented Customers",
            len(rfm_df)
        )

        col2.metric(
            "Customer Segments",
            rfm_df["segment"].nunique()
        )

        # Segment distribution chart
        st.subheader("Customer Segment Distribution")

        segment_chart = px.pie(
            segment_counts,
            names="Segment",
            values="Customers",
            title="Customer Distribution by Segment",
            hole=0.4
        )

        st.plotly_chart(
            segment_chart,
            width="stretch"
        )

        # Detailed customer segmentation table
        st.subheader("Customer RFM Details")

        display_df = rfm_df[[
            "customer",
            "recency_days",
            "frequency",
            "monetary_value",
            "rfm_score",
            "segment"
        ]].rename(columns={
            "customer": "Customer",
            "recency_days": "Recency (Days)",
            "frequency": "Frequency",
            "monetary_value": "Monetary Value (₹)",
            "rfm_score": "RFM Score",
            "segment": "Customer Segment"
        })

        display_df["Monetary Value (₹)"] = (
            display_df["Monetary Value (₹)"]
            .map(lambda value: f"₹{value:,.2f}")
        )

        st.dataframe(
            display_df,
            width="stretch",
            hide_index=True
        )

        # Segment summary table
        st.subheader("Segment-wise Customer Count")

        st.dataframe(
            segment_counts,
            width="stretch",
            hide_index=True
        )

    else:
        st.info("No customer segmentation data available.")

except Exception as error:
    st.error(f"Unable to load customer segmentation: {error}")

