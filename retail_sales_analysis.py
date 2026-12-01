
# ============================================================
# PROJECT 4: RETAIL SALES & BUSINESS PERFORMANCE ANALYTICS
# Business Scenario: Retail Sales Data Analyst
# Tools: Python, Pandas, NumPy, Matplotlib, Seaborn
# ============================================================

# 1. IMPORT LIBRARIES

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import warnings

warnings.filterwarnings("ignore")
sns.set_theme(style="whitegrid")

# ============================================================
# 2. FILE PATHS AND OUTPUT FOLDER
# ============================================================

ORDERS_FILE = "Data/Orders_UTF8_clean.tsv"
RETURNS_FILE = "Data/Returns.csv"

OUTPUT_FOLDER = Path("Python_Outputs")
OUTPUT_FOLDER.mkdir(exist_ok=True)

# ============================================================
# 3. LOAD DATASETS
# ============================================================

orders = pd.read_csv(ORDERS_FILE, sep="\t")
returns = pd.read_csv(RETURNS_FILE)

print("\nDATASETS LOADED SUCCESSFULLY")
print("Orders:", orders.shape)
print("Returns:", returns.shape)

# ============================================================
# 4. STANDARDIZE COLUMN NAMES
# ============================================================

def standardize_columns(df):
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_", regex=False)
        .str.replace("-", "_", regex=False)
    )
    return df

orders = standardize_columns(orders)
returns = standardize_columns(returns)

# ============================================================
# 5. DATA INSPECTION
# ============================================================

print("\n========== DATA INSPECTION ==========")

print("\nOrders First 5 Rows:")
print(orders.head())

print("\nOrders Information:")
orders.info()

print("\nOrders Data Types:")
print(orders.dtypes)

print("\nMissing Values:")
print(orders.isnull().sum())

print("\nDuplicate Rows:", orders.duplicated().sum())

print("\nReturns Missing Values:")
print(returns.isnull().sum())

# ============================================================
# 6. DATA CLEANING
# ============================================================

orders = orders.drop_duplicates().copy()
returns = returns.drop_duplicates().copy()

orders["order_date"] = pd.to_datetime(
    orders["order_date"], errors="coerce"
)

orders["ship_date"] = pd.to_datetime(
    orders["ship_date"], errors="coerce"
)

numeric_columns = ["sales", "profit", "quantity", "discount"]

for col in numeric_columns:
    orders[col] = pd.to_numeric(
        orders[col], errors="coerce"
    )

# Remove rows missing essential analysis fields
orders = orders.dropna(
    subset=[
        "order_id",
        "customer_id",
        "product_id",
        "order_date",
        "sales",
        "profit",
        "quantity"
    ]
).copy()

orders["order_id"] = orders["order_id"].astype(str).str.strip()
returns["order_id"] = returns["order_id"].astype(str).str.strip()

print("\n========== CLEANING COMPLETE ==========")
print("Cleaned Orders:", orders.shape)
print("Cleaned Returns:", returns.shape)

# ============================================================
# 7. KPI CALCULATIONS
# ============================================================

total_sales = orders["sales"].sum()
total_profit = orders["profit"].sum()
total_orders = orders["order_id"].nunique()
total_customers = orders["customer_id"].nunique()
total_quantity = orders["quantity"].sum()

average_order_value = total_sales / total_orders

profit_margin = (
    total_profit / total_sales * 100
    if total_sales else 0
)

returned_orders = returns["order_id"].nunique()

return_rate = (
    returned_orders / total_orders * 100
    if total_orders else 0
)

customer_order_counts = (
    orders.groupby("customer_id")["order_id"].nunique()
)

repeat_customers = (customer_order_counts > 1).sum()

repeat_customer_rate = (
    repeat_customers / total_customers * 100
    if total_customers else 0
)

kpi_summary = pd.DataFrame({
    "KPI": [
        "Total Sales",
        "Total Profit",
        "Total Orders",
        "Total Customers",
        "Total Quantity",
        "Average Order Value",
        "Profit Margin (%)",
        "Returned Orders",
        "Return Rate (%)",
        "Repeat Customers",
        "Repeat Customer Rate (%)"
    ],
    "Value": [
        total_sales,
        total_profit,
        total_orders,
        total_customers,
        total_quantity,
        average_order_value,
        profit_margin,
        returned_orders,
        return_rate,
        repeat_customers,
        repeat_customer_rate
    ]
})

print("\n========== KPI SUMMARY ==========")
print(kpi_summary.round(2))

# ============================================================
# 8. REPORT 1: REGIONAL PERFORMANCE
# ============================================================

regional_report = (
    orders.groupby("region")
    .agg(
        total_sales=("sales", "sum"),
        total_profit=("profit", "sum"),
        total_orders=("order_id", "nunique")
    )
    .reset_index()
    .sort_values("total_sales", ascending=False)
)

print("\nREPORT 1: REGIONAL PERFORMANCE")
print(regional_report.round(2))

# ============================================================
# 9. REPORT 2: CATEGORY & SUB-CATEGORY PERFORMANCE
# ============================================================

category_report = (
    orders.groupby(["category", "sub_category"])
    .agg(
        total_sales=("sales", "sum"),
        total_profit=("profit", "sum"),
        total_quantity=("quantity", "sum"),
        total_orders=("order_id", "nunique")
    )
    .reset_index()
)

category_report["profit_margin_percentage"] = (
    category_report["total_profit"]
    / category_report["total_sales"].replace(0, np.nan)
    * 100
)

category_report = category_report.sort_values(
    "total_sales", ascending=False
)

print("\nREPORT 2: CATEGORY PERFORMANCE")
print(category_report.round(2))

# ============================================================
# 10. REPORT 3: CUSTOMER SEGMENT PERFORMANCE
# ============================================================

segment_report = (
    orders.groupby("segment")
    .agg(
        total_sales=("sales", "sum"),
        total_profit=("profit", "sum"),
        total_quantity=("quantity", "sum"),
        total_orders=("order_id", "nunique"),
        total_customers=("customer_id", "nunique")
    )
    .reset_index()
    .sort_values("total_sales", ascending=False)
)

print("\nREPORT 3: SEGMENT PERFORMANCE")
print(segment_report.round(2))

# ============================================================
# 11. REPORT 4: MONTHLY SALES & PROFIT TREND
# ============================================================

orders["year"] = orders["order_date"].dt.year
orders["month"] = orders["order_date"].dt.month
orders["month_name"] = orders["order_date"].dt.month_name()

monthly_report = (
    orders.groupby(["year", "month", "month_name"])
    .agg(
        total_sales=("sales", "sum"),
        total_profit=("profit", "sum"),
        total_orders=("order_id", "nunique")
    )
    .reset_index()
    .sort_values(["year", "month"])
)

monthly_report["sales_growth_percentage"] = (
    monthly_report["total_sales"].pct_change() * 100
)

print("\nREPORT 4: MONTHLY PERFORMANCE")
print(monthly_report.round(2))

# ============================================================
# 12. REPORT 5: TOP 10 CUSTOMERS BY SALES
# ============================================================

customer_sales_report = (
    orders.groupby(["customer_id", "customer_name"])
    .agg(
        total_sales=("sales", "sum"),
        total_profit=("profit", "sum"),
        total_orders=("order_id", "nunique")
    )
    .reset_index()
    .sort_values("total_sales", ascending=False)
    .head(10)
)

print("\nREPORT 5: TOP 10 CUSTOMERS")
print(customer_sales_report.round(2))

# ============================================================
# 13. REPORT 6: SHIPPING MODE PERFORMANCE
# ============================================================

shipping_report = (
    orders.groupby("ship_mode")
    .agg(
        total_sales=("sales", "sum"),
        total_profit=("profit", "sum"),
        total_quantity=("quantity", "sum"),
        total_orders=("order_id", "nunique")
    )
    .reset_index()
    .sort_values("total_sales", ascending=False)
)

print("\nREPORT 6: SHIPPING PERFORMANCE")
print(shipping_report.round(2))

# ============================================================
# 14. REPORT 7: TOP 10 PRODUCTS BY SALES
# ============================================================

product_report = (
    orders.groupby(["product_id", "product_name"])
    .agg(
        total_sales=("sales", "sum"),
        total_profit=("profit", "sum"),
        total_quantity=("quantity", "sum")
    )
    .reset_index()
    .sort_values("total_sales", ascending=False)
    .head(10)
)

print("\nREPORT 7: TOP 10 PRODUCTS")
print(product_report.round(2))

# ============================================================
# 15. CUSTOMER PURCHASE SUMMARY
# ============================================================

customer_purchase_report = (
    orders.groupby(["customer_id", "customer_name"])
    .agg(
        total_orders=("order_id", "nunique"),
        total_sales=("sales", "sum"),
        total_profit=("profit", "sum")
    )
    .reset_index()
    .sort_values("total_orders", ascending=False)
    .head(10)
)

print("\nCUSTOMER PURCHASE SUMMARY")
print(customer_purchase_report.round(2))

# ============================================================
# 16. RETURNS ANALYSIS
# ============================================================

returned_order_ids = set(returns["order_id"].dropna().unique())

orders["is_returned"] = orders["order_id"].isin(
    returned_order_ids
)

# Return rate by region
region_returns = (
    orders.groupby("region")
    .agg(total_orders=("order_id", "nunique"))
    .reset_index()
)

returned_region = (
    orders[orders["is_returned"]]
    .groupby("region")["order_id"]
    .nunique()
    .reset_index(name="returned_orders")
)

region_returns = region_returns.merge(
    returned_region, on="region", how="left"
)

region_returns["returned_orders"] = (
    region_returns["returned_orders"].fillna(0)
)

region_returns["return_rate_percentage"] = (
    region_returns["returned_orders"]
    / region_returns["total_orders"] * 100
)

print("\nRETURN RATE BY REGION")
print(region_returns.round(2))

# Return rate by category
category_returns = (
    orders.groupby("category")
    .agg(total_orders=("order_id", "nunique"))
    .reset_index()
)

returned_category = (
    orders[orders["is_returned"]]
    .groupby("category")["order_id"]
    .nunique()
    .reset_index(name="returned_orders")
)

category_returns = category_returns.merge(
    returned_category, on="category", how="left"
)

category_returns["returned_orders"] = (
    category_returns["returned_orders"].fillna(0)
)

category_returns["return_rate_percentage"] = (
    category_returns["returned_orders"]
    / category_returns["total_orders"] * 100
)

print("\nRETURN RATE BY CATEGORY")
print(category_returns.round(2))

# Return rate by sub-category
subcategory_returns = (
    orders.groupby(["category", "sub_category"])
    .agg(total_orders=("order_id", "nunique"))
    .reset_index()
)

returned_subcategory = (
    orders[orders["is_returned"]]
    .groupby(["category", "sub_category"])["order_id"]
    .nunique()
    .reset_index(name="returned_orders")
)

subcategory_returns = subcategory_returns.merge(
    returned_subcategory,
    on=["category", "sub_category"],
    how="left"
)

subcategory_returns["returned_orders"] = (
    subcategory_returns["returned_orders"].fillna(0)
)

subcategory_returns["return_rate_percentage"] = (
    subcategory_returns["returned_orders"]
    / subcategory_returns["total_orders"] * 100
)

print("\nRETURN RATE BY SUB-CATEGORY")
print(subcategory_returns.round(2))

# ============================================================
# 17. DATA VISUALISATION
# ============================================================

# Chart 1: Regional Sales
plt.figure(figsize=(9, 5))
sns.barplot(data=regional_report, x="region", y="total_sales")
plt.title("Total Sales by Region")
plt.tight_layout()
plt.savefig(OUTPUT_FOLDER / "01_Regional_Sales.png")
plt.show()

# Chart 2: Category Sales
category_chart = (
    orders.groupby("category")["sales"]
    .sum().reset_index()
)

plt.figure(figsize=(8, 5))
sns.barplot(data=category_chart, x="category", y="sales")
plt.title("Sales by Category")
plt.tight_layout()
plt.savefig(OUTPUT_FOLDER / "02_Category_Sales.png")
plt.show()

# Chart 3: Segment Sales
plt.figure(figsize=(8, 5))
sns.barplot(data=segment_report, x="segment", y="total_sales")
plt.title("Sales by Customer Segment")
plt.tight_layout()
plt.savefig(OUTPUT_FOLDER / "03_Segment_Sales.png")
plt.show()

# Chart 4: Monthly Sales
monthly_report["year_month"] = (
    monthly_report["year"].astype(str) + "-"
    + monthly_report["month"].astype(str).str.zfill(2)
)

plt.figure(figsize=(12, 5))
sns.lineplot(
    data=monthly_report,
    x="year_month",
    y="total_sales",
    marker="o"
)
plt.title("Monthly Sales Trend")
plt.xticks(rotation=60)
plt.tight_layout()
plt.savefig(OUTPUT_FOLDER / "04_Monthly_Sales.png")
plt.show()

# Chart 5: Top 10 Customers
plt.figure(figsize=(10, 6))
sns.barplot(
    data=customer_sales_report,
    x="total_sales",
    y="customer_name"
)
plt.title("Top 10 Customers by Sales")
plt.tight_layout()
plt.savefig(OUTPUT_FOLDER / "05_Top_Customers.png")
plt.show()

# Chart 6: Shipping Mode
plt.figure(figsize=(8, 5))
sns.barplot(
    data=shipping_report,
    x="ship_mode",
    y="total_sales"
)
plt.title("Sales by Shipping Mode")
plt.tight_layout()
plt.savefig(OUTPUT_FOLDER / "06_Shipping_Mode.png")
plt.show()

# Chart 7: Top 10 Products
plt.figure(figsize=(10, 7))
sns.barplot(
    data=product_report,
    x="total_sales",
    y="product_name"
)
plt.title("Top 10 Products by Sales")
plt.tight_layout()
plt.savefig(OUTPUT_FOLDER / "07_Top_Products.png")
plt.show()

# Chart 8: Sales vs Profit
plt.figure(figsize=(8, 5))
sns.scatterplot(
    data=orders,
    x="sales",
    y="profit",
    hue="category"
)
plt.title("Sales vs Profit by Category")
plt.tight_layout()
plt.savefig(OUTPUT_FOLDER / "08_Sales_vs_Profit.png")
plt.show()

# ============================================================
# 18. EXPORT REPORTS
# ============================================================

reports = {
    "KPI_Summary": kpi_summary,
    "Regional_Performance": regional_report,
    "Category_Performance": category_report,
    "Segment_Performance": segment_report,
    "Monthly_Performance": monthly_report,
    "Top_10_Customers": customer_sales_report,
    "Shipping_Performance": shipping_report,
    "Top_10_Products": product_report,
    "Customer_Purchase_Summary": customer_purchase_report,
    "Return_Rate_by_Region": region_returns,
    "Return_Rate_by_Category": category_returns,
    "Return_Rate_by_Subcategory": subcategory_returns
}

for report_name, report_data in reports.items():
    report_data.to_csv(
        OUTPUT_FOLDER / f"{report_name}.csv",
        index=False
    )

# ============================================================
# 19. FINAL VALIDATION
# ============================================================

print("\n========== FINAL PROJECT VALIDATION ==========")

print("Orders Rows:", len(orders))
print("Returns Rows:", len(returns))
print("Total Sales:", round(total_sales, 2))
print("Total Profit:", round(total_profit, 2))
print("Total Orders:", total_orders)
print("Total Customers:", total_customers)
print("Total Quantity:", total_quantity)
print("Average Order Value:", round(average_order_value, 2))
print("Profit Margin:", round(profit_margin, 2), "%")
print("Returned Orders:", returned_orders)
print("Return Rate:", round(return_rate, 2), "%")

print("\nReports saved in:", OUTPUT_FOLDER.resolve())
print("\nPROJECT 4 PYTHON ANALYSIS COMPLETED!")
