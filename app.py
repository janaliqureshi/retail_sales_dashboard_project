import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Retail Sales Analytics", page_icon="📊", layout="wide")

@st.cache_data
def load_data():
    data = pd.read_csv("retail_sales_clean.csv")
    data["Order_Date"] = pd.to_datetime(data["Order_Date"])
    return data

df = load_data()

st.title("📊 Retail Sales Analytics Dashboard")
st.caption("A clean, interactive overview of sales performance | Sample dataset | PKR")

with st.sidebar:
    st.header("Dashboard Filters")
    regions = st.multiselect("Select region", sorted(df["Region"].unique()), default=sorted(df["Region"].unique()))
    categories = st.multiselect("Select category", sorted(df["Category"].unique()), default=sorted(df["Category"].unique()))
    date_range = st.date_input(
        "Order date range",
        value=(df["Order_Date"].min().date(), df["Order_Date"].max().date()),
        min_value=df["Order_Date"].min().date(),
        max_value=df["Order_Date"].max().date()
    )

filtered = df[df["Region"].isin(regions) & df["Category"].isin(categories)].copy()
if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
    start, end = pd.to_datetime(date_range[0]), pd.to_datetime(date_range[1])
    filtered = filtered[filtered["Order_Date"].between(start, end)]

if filtered.empty:
    st.warning("No records match these filters. Please change your selections.")
    st.stop()

total_sales = filtered["Sales_PKR"].sum()
orders = filtered["Order_ID"].nunique()
units = filtered["Quantity"].sum()
avg_order = total_sales / orders if orders else 0

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Sales", f"PKR {total_sales:,.0f}")
c2.metric("Total Orders", f"{orders:,}")
c3.metric("Units Sold", f"{units:,}")
c4.metric("Average Order Value", f"PKR {avg_order:,.0f}")

st.divider()
left, right = st.columns(2)
with left:
    monthly = filtered.set_index("Order_Date").resample("MS")["Sales_PKR"].sum().reset_index()
    fig = px.line(monthly, x="Order_Date", y="Sales_PKR", markers=True,
                  title="Monthly Sales Trend", labels={"Order_Date":"Month", "Sales_PKR":"Sales (PKR)"})
    st.plotly_chart(fig, use_container_width=True)
with right:
    by_cat = filtered.groupby("Category", as_index=False)["Sales_PKR"].sum().sort_values("Sales_PKR", ascending=False)
    fig = px.bar(by_cat, x="Category", y="Sales_PKR", color="Category",
                 title="Sales by Category", labels={"Sales_PKR":"Sales (PKR)"})
    st.plotly_chart(fig, use_container_width=True)

left, right = st.columns(2)
with left:
    by_region = filtered.groupby("Region", as_index=False)["Sales_PKR"].sum().sort_values("Sales_PKR", ascending=False)
    fig = px.bar(by_region, x="Region", y="Sales_PKR", color="Region",
                 title="Sales by Region", labels={"Sales_PKR":"Sales (PKR)"})
    st.plotly_chart(fig, use_container_width=True)
with right:
    payment = filtered.groupby("Payment_Method", as_index=False)["Order_ID"].count().rename(columns={"Order_ID":"Orders"})
    fig = px.pie(payment, names="Payment_Method", values="Orders", hole=0.45, title="Orders by Payment Method")
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Order Details")
st.dataframe(filtered.sort_values("Order_Date", ascending=False), use_container_width=True, hide_index=True)

st.download_button(
    "⬇️ Download filtered data as CSV",
      data=filtered.to_csv(index=False).encode("utf-8"),
    file_name="filtered_retail_sales.csv",
    mime="text/csv"
)
st.caption("Note: This is a generated sample dataset for portfolio and dashboard practice, not real business records.")
