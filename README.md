# Retail Sales Analytics Dashboard

An interactive Streamlit dashboard built with Python, Pandas and Plotly.

## Features
- KPI cards: total sales, orders, units sold and average order value
- Filters for region, product category and date range
- Monthly sales trend
- Sales by category and region
- Payment method breakdown
- Searchable-style order detail table and CSV download

## Run locally
1. Install Python.
2. Open this folder in VS Code.
3. Open the VS Code terminal and run:

```bash
pip install -r requirements.txt
streamlit run app.py
```

Keep `retail_sales_clean.csv` in the same folder as `app.py`.

## Dataset
`retail_sales_clean.csv` contains 650 generated sample retail orders dated across 2025. Currency is PKR. It is synthetic practice data, not real customer or company data.
