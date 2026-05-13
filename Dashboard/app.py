import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

st.set_page_config(page_title="Sales Dashboard", layout="wide")

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_FILE = BASE_DIR / "data" / "cleaned" / "cleaned_sales_data.csv"

st.title("Sales Data Cleaning and Dashboard")
st.write("This dashboard summarizes cleaned sales data and shows monthly business performance.")

@st.cache_data
def load_data():
    df = pd.read_csv(DATA_FILE, parse_dates=["order_date"])
    return df

sales = load_data()

# Sidebar filters
st.sidebar.header("Filters")
category_options = sorted(sales["category"].dropna().unique())
selected_categories = st.sidebar.multiselect("Select category", category_options, default=category_options)

city_options = sorted(sales["city"].dropna().unique())
selected_cities = st.sidebar.multiselect("Select city", city_options, default=city_options)

filtered = sales[
    (sales["category"].isin(selected_categories)) &
    (sales["city"].isin(selected_cities))
]

# KPI cards
col1, col2, col3, col4 = st.columns(4)

total_sales = filtered["sales"].sum()
total_orders = filtered["order_id"].nunique()
total_quantity = filtered["quantity"].sum()
avg_order_value = total_sales / total_orders if total_orders else 0

col1.metric("Total Sales", f"${total_sales:,.2f}")
col2.metric("Total Orders", f"{total_orders:,}")
col3.metric("Quantity Sold", f"{total_quantity:,.0f}")
col4.metric("Avg Order Value", f"${avg_order_value:,.2f}")

st.subheader("Monthly Sales Trend")
monthly_sales = filtered.groupby("year_month", as_index=False)["sales"].sum().sort_values("year_month")
fig, ax = plt.subplots(figsize=(10, 4))
ax.plot(monthly_sales["year_month"], monthly_sales["sales"], marker="o")
ax.set_xlabel("Month")
ax.set_ylabel("Sales")
ax.set_title("Monthly Sales Trend")
plt.xticks(rotation=45)
st.pyplot(fig)

left, right = st.columns(2)

with left:
    st.subheader("Top Products")
    top_products = filtered.groupby("product", as_index=False)["sales"].sum().sort_values("sales", ascending=False).head(10)
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.bar(top_products["product"], top_products["sales"])
    ax.set_xlabel("Product")
    ax.set_ylabel("Sales")
    ax.set_title("Top Products by Sales")
    plt.xticks(rotation=45, ha="right")
    st.pyplot(fig)

with right:
    st.subheader("Sales by Category")
    category_sales = filtered.groupby("category", as_index=False)["sales"].sum().sort_values("sales", ascending=False)
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.bar(category_sales["category"], category_sales["sales"])
    ax.set_xlabel("Category")
    ax.set_ylabel("Sales")
    ax.set_title("Sales by Category")
    plt.xticks(rotation=45, ha="right")
    st.pyplot(fig)

st.subheader("Cleaned Data Preview")
st.dataframe(filtered.head(50))
