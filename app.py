import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================================

# 1. PAGE CONFIGURATION

# ==========================================

st.set_page_config(
page_title="Retail Sales Analytics Dashboard",
page_icon="📊",
layout="wide"
)

# ==========================================

# 2. CUSTOM CSS

# ==========================================

# st.markdown("""\<style>  .main {     background-color: #f8f9fc; }  [data-testid="stMetric"] {     background-color: white;     border: 1px solid #e5e7eb;     padding: 18px;     border-radius: 12px; }  [data-testid="stMetricLabel"] {     color: #555; }  h1 {     color: #243b55; }  h2, h3 {     color: #334e68; }  \</style>

# """, unsafe_allow_html=True)

# ==========================================
# 3. LOAD DATASET
# ==========================================

@st.cache_data
def load_data():

    df = pd.read_csv("b2b_invoices.csv")

    # Convert date columns
    df["order_date"] = pd.to_datetime(
        df["order_date"],
        dayfirst=True,
        errors="coerce"
    )

    df["ship_date"] = pd.to_datetime(
        df["ship_date"],
        dayfirst=True,
        errors="coerce"
    )

    # Convert numerical columns
    numeric_columns = [
        "quantity",
        "unit_cost",
        "unit_price",
        "revenue",
        "cost",
        "margin"
    ]

    for col in numeric_columns:
        df[col] = pd.to_numeric(
            df[col],
            errors="coerce"
        )

    return df


try:
    df = load_data()

except FileNotFoundError:
    st.error("Dataset not found! Check b2b_invoices.csv location.")
    st.stop()

except Exception as e:
    st.error(f"Error loading dataset: {e}")
    st.stop()

# ==========================================

# 4. DASHBOARD TITLE

# ==========================================

st.title("📊 Retail Sales Analytics Dashboard")

st.markdown("""

### B2B Retail Sales Data Analysis

An interactive dashboard to analyze sales performance,
customer behaviour, product performance and business profitability.
""")

st.divider()

# ==========================================

# 5. DATA CLEANING

# ==========================================

# Remove exact duplicate rows

df = df.drop_duplicates()

# Remove rows without important transaction information

df = df.dropna(
subset=["order_date", "revenue"]
)

# ==========================================

# 6. SIDEBAR FILTERS

# ==========================================

st.sidebar.title("🔍 Dashboard Filters")

# Date filter

min_date = df["order_date"].min().date()
max_date = df["order_date"].max().date()

date_range = st.sidebar.date_input(
"Select Date Range",
value=(min_date, max_date),
min_value=min_date,
max_value=max_date
)

# Country filter

countries = sorted(
df["countery"].dropna().unique().tolist()
)

selected_countries = st.sidebar.multiselect(
"Select Country",
countries,
default=countries
)

# Category filter

categories = sorted(
df["category"].dropna().unique().tolist()
)

selected_categories = st.sidebar.multiselect(
"Select Category",
categories,
default=categories
)

# Segment filter

segments = sorted(
df["segment"].dropna().unique().tolist()
)

selected_segments = st.sidebar.multiselect(
"Select Customer Segment",
segments,
default=segments
)

# Apply filters

filtered_df = df.copy()

if len(date_range) == 2:

    # ```
    start_date, end_date = date_range

    filtered_df = filtered_df[
    (filtered_df["order_date"].dt.date >= start_date) &
    (filtered_df["order_date"].dt.date <= end_date)
    ]
    # ```

filtered_df = filtered_df[
filtered_df["countery"].isin(selected_countries) &
filtered_df["category"].isin(selected_categories) &
filtered_df["segment"].isin(selected_segments)
]

if filtered_df.empty:

    # ```
    st.warning("No data available for selected filters.")
    st.stop()
    # ```

# ==========================================

# 7. KPI CALCULATIONS

# ==========================================

total_revenue = filtered_df["revenue"].sum()

total_cost = filtered_df["cost"].sum()

total_margin = filtered_df["margin"].sum()

total_orders = filtered_df["invoice_no"].nunique()

total_customers = filtered_df["customer_id"].nunique()

total_products = filtered_df["product_id"].nunique()

total_quantity = filtered_df["quantity"].sum()

avg_order_value = (
total_revenue / total_orders
if total_orders > 0 else 0
)

avg_selling_price = (
total_revenue / total_quantity
if total_quantity > 0 else 0
)

avg_order_quantity = (
total_quantity / total_orders
if total_orders > 0 else 0
)

avg_customer_revenue = (
total_revenue / total_customers
if total_customers > 0 else 0
)

profit_margin_percentage = (
    (total_margin / total_revenue) * 100
    if total_revenue != 0 else 0
)
# ==========================================

# 8. KPI CARDS

# ==========================================

st.header("📌 Business Performance KPIs")

# First row

col1, col2, col3, col4 = st.columns(4)

col1.metric(
"💰 Total Revenue",
f"{total_revenue:,.2f}"
)

col2.metric(
"💸 Total Cost",
f"{total_cost:,.2f}"
)

col3.metric(
"📈 Total Margin",
f"{total_margin:,.2f}"
)

col4.metric(
"📊 Margin %",
f"{profit_margin_percentage:.2f}%"
)

# Second row

col1, col2, col3, col4 = st.columns(4)

col1.metric(
"🧾 Total Orders",
f"{total_orders:,}"
)

col2.metric(
"👥 Total Customers",
f"{total_customers:,}"
)

col3.metric(
"📦 Total Products",
f"{total_products:,}"
)

col4.metric(
"🛒 Total Quantity Sold",
f"{total_quantity:,.0f}"
)

# Third row

col1, col2, col3, col4 = st.columns(4)

col1.metric(
"💳 Average Order Value",
f"{avg_order_value:,.2f}"
)

col2.metric(
"🏷️ Average Selling Price",
f"{avg_selling_price:,.2f}"
)

col3.metric(
"📦 Average Order Quantity",
f"{avg_order_quantity:.2f}"
)

col4.metric(
"👤 Average Customer Revenue",
f"{avg_customer_revenue:,.2f}"
)

st.divider()

# ==========================================

# 9. MONTHLY SALES TREND

# ==========================================

st.header("📅 Monthly Sales Analysis")

monthly_sales = (
filtered_df
.set_index("order_date")
.resample("ME")["revenue"]
.sum()
)

fig, ax = plt.subplots(figsize=(12, 5))

ax.plot(
monthly_sales.index,
monthly_sales.values,
marker="o",
linewidth=2
)

ax.set_title("Monthly Sales Trend")
ax.set_xlabel("Month")
ax.set_ylabel("Revenue")

ax.grid(True, alpha=0.3)

plt.xticks(rotation=45)

st.pyplot(fig)
plt.close(fig)

# ==========================================

# 10. QUARTERLY SALES ANALYSIS

# ==========================================

st.header("📊 Quarterly Sales Analysis")

quarterly_sales = (
filtered_df
.set_index("order_date")
.resample("QE")["revenue"]
.sum()
)

fig, ax = plt.subplots(figsize=(10, 5))

ax.bar(
quarterly_sales.index.astype(str),
quarterly_sales.values
)

ax.set_title("Quarterly Revenue")
ax.set_xlabel("Quarter")
ax.set_ylabel("Revenue")

plt.xticks(rotation=45)

st.pyplot(fig)
plt.close(fig)

# ==========================================

# 11. TOP 10 BEST-SELLING PRODUCTS

# ==========================================

st.header("🏆 Top 10 Best-Selling Products")

top_products = (
filtered_df
.groupby("product")["quantity"]
.sum()
.sort_values(ascending=False)
.head(10)
)

fig, ax = plt.subplots(figsize=(11, 5))

top_products.sort_values().plot(
kind="barh",
ax=ax
)

ax.set_title("Top 10 Products by Quantity Sold")
ax.set_xlabel("Quantity Sold")
ax.set_ylabel("Product")

st.pyplot(fig)
plt.close(fig)

# ==========================================

# 12. TOP 10 PRODUCTS BY REVENUE

# ==========================================

st.header("💰 Top 10 Products by Revenue")

product_revenue = (
filtered_df
.groupby("product")["revenue"]
.sum()
.sort_values(ascending=False)
.head(10)
)

fig, ax = plt.subplots(figsize=(11, 5))

product_revenue.sort_values().plot(
kind="barh",
ax=ax
)

ax.set_title("Top 10 Revenue Generating Products")
ax.set_xlabel("Revenue")
ax.set_ylabel("Product")

st.pyplot(fig)
plt.close(fig)

# ==========================================

# 13. CATEGORY-WISE REVENUE

# ==========================================

st.header("📂 Category-wise Revenue")

category_revenue = (
filtered_df
.groupby("category")["revenue"]
.sum()
.sort_values(ascending=False)
)

col1, col2 = st.columns(2)

with col1:

    # ```
    st.dataframe(
        category_revenue.reset_index(),
        use_container_width=True
    )
    # ```

with col2:

    # ```
    fig, ax = plt.subplots(figsize=(7, 5))

    category_revenue.plot(
        kind="pie",
        autopct="%1.1f%%",
        ax=ax
    )

    ax.set_ylabel("")

    st.pyplot(fig)

    plt.close(fig)
    # ```

# ==========================================

# 14. TOP 10 CUSTOMERS

# ==========================================

st.header("👥 Top 10 Customers by Revenue")

customer_revenue = (
filtered_df
.groupby("customer")["revenue"]
.sum()
.sort_values(ascending=False)
.head(10)
)

fig, ax = plt.subplots(figsize=(11, 5))

customer_revenue.sort_values().plot(
kind="barh",
ax=ax
)

ax.set_title("Top 10 Customers by Revenue")
ax.set_xlabel("Revenue")
ax.set_ylabel("Customer")

st.pyplot(fig)

plt.close(fig)

# ==========================================

# 15. COUNTRY-WISE REVENUE

# ==========================================

st.header("🌍 Geographical Sales Analysis")

country_revenue = (
filtered_df
.groupby("countery")["revenue"]
.sum()
.sort_values(ascending=False)
.head(10)
)

fig, ax = plt.subplots(figsize=(11, 5))

country_revenue.sort_values().plot(
kind="barh",
ax=ax
)

ax.set_title("Top 10 Countries by Revenue")
ax.set_xlabel("Revenue")
ax.set_ylabel("Country")

st.pyplot(fig)

plt.close(fig)

# ==========================================

# 16. REVENUE VS COST ANALYSIS

# ==========================================

st.header("💹 Revenue vs Cost Analysis")

financial_data = pd.DataFrame({
"Revenue": [total_revenue],
"Cost": [total_cost],
"Margin": [total_margin]
})

st.bar_chart(financial_data.T)

# ==========================================

# 17. PROFIT MARGIN ANALYSIS

# ==========================================

st.header("📈 Category-wise Margin Analysis")

category_margin = (
filtered_df
.groupby("category")["margin"]
.sum()
.sort_values(ascending=False)
)

fig, ax = plt.subplots(figsize=(10, 5))

category_margin.plot(
kind="bar",
ax=ax
)

ax.set_title("Category-wise Total Margin")
ax.set_xlabel("Category")
ax.set_ylabel("Margin")

plt.xticks(rotation=45)

st.pyplot(fig)

plt.close(fig)

# ==========================================

# 18. CORRELATION HEATMAP

# ==========================================

st.header("🔥 Correlation Analysis")

numerical_columns = [
"quantity",
"unit_cost",
"unit_price",
"revenue",
"cost",
"margin"
]

correlation = filtered_df[
numerical_columns
].corr()

fig, ax = plt.subplots(figsize=(10, 6))

sns.heatmap(
correlation,
annot=True,
cmap="coolwarm",
fmt=".2f",
ax=ax
)

ax.set_title("Sales Data Correlation Heatmap")

st.pyplot(fig)

plt.close(fig)

# ==========================================

# 19. QUANTITY DISTRIBUTION

# ==========================================

st.header("📦 Product Quantity Distribution")

fig, ax = plt.subplots(figsize=(10, 5))

sns.histplot(
filtered_df["quantity"].dropna(),
bins=20,
kde=True,
ax=ax
)

ax.set_title("Distribution of Product Quantity")
ax.set_xlabel("Quantity")
ax.set_ylabel("Frequency")

st.pyplot(fig)

plt.close(fig)

# ==========================================

# 20. DATASET PREVIEW

# ==========================================

st.header("📋 Dataset Preview")

st.dataframe(
filtered_df,
use_container_width=True
)

# ==========================================

# 21. DOWNLOAD FILTERED DATA

# ==========================================

st.header("⬇️ Download Filtered Dataset")

csv = filtered_df.to_csv(
index=False
).encode("utf-8")

st.download_button(
label="Download CSV",
data=csv,
file_name="filtered_retail_sales.csv",
mime="text/csv"
)

# ==========================================

# 22. FOOTER

# ==========================================

st.divider()

st.markdown("""


### 📊 Retail Sales Analytics Dashboard

Developed by **Dolly Raj**

Built using Python, Pandas, Streamlit, Matplotlib and Seaborn.


""", unsafe_allow_html=True)
