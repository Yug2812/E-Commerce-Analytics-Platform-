import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import streamlit as st
import plotly.express as px
import pandas as pd

from src.ingestion.loader import load_orders
from src.analytics.sales_analysis import (
    revenue_by_category,
    monthly_revenue,
    top_products
)
from src.kpi.calculations import calculate_kpis

st.set_page_config(
    page_title="E-Commerce Analytics",
    page_icon="🛒",
    layout="wide"
)

st.title("E-Commerce Analytics Platform")
st.caption("Business performance and customer analytics dashboard")

df = load_orders("data/sample/orders.csv")
kpis = calculate_kpis(df)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Revenue", f"₹{kpis['total_revenue']:,.0f}")
col2.metric("Total Orders", kpis["total_orders"])
col3.metric("Total Customers", kpis["total_customers"])
col4.metric("Average Order Value", f"₹{kpis['average_order_value']:,.0f}")

st.divider()

left, right = st.columns(2)

with left:
    st.subheader("Monthly Revenue")
    monthly_df = pd.DataFrame(
        list(monthly_revenue(df).items()),
        columns=["Month", "Revenue"]
    )
    fig = px.line(
        monthly_df, x="Month", y="Revenue",
        markers=True, title="Monthly Sales Trend"
    )
    st.plotly_chart(fig, use_container_width=True)

with right:
    st.subheader("Revenue by Category")
    category_df = pd.DataFrame(
        list(revenue_by_category(df).items()),
        columns=["Category", "Revenue"]
    )
    fig = px.pie(
        category_df, names="Category",
        values="Revenue", title="Category Revenue Distribution"
    )
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Top Performing Products")

product_df = pd.DataFrame(
    list(top_products(df).items()),
    columns=["Product", "Revenue"]
)

fig = px.bar(
    product_df, x="Product", y="Revenue",
    title="Product Revenue Comparison"
)
st.plotly_chart(fig, use_container_width=True)

st.subheader("Order Dataset")
st.dataframe(df, use_container_width=True)
