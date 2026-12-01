# Retail Sales & Business Performance Analytics

**End-to-end retail business analysis using Excel, MySQL, Python and Power BI**

## 1. Project Overview

This project focuses on analysing retail sales, profitability, customer purchasing behaviour, product performance, shipping operations and product returns.

Using the Sample Superstore dataset, the project follows an end-to-end data analytics workflow across four tools:

- **Microsoft Excel:** Data exploration, analysis, KPI calculations and interactive dashboard.
- **MySQL:** Data querying, aggregation and business analysis using SQL.
- **Python:** Data analysis, reporting and visualisation using Pandas and Matplotlib.
- **Power BI:** Data modelling, DAX measures and interactive business dashboards.

The objective is to transform raw retail transaction data into meaningful business insights that can support data-driven decision-making.

## 2. Business Problem

A retail business generates large volumes of transaction data across different regions, product categories, customer segments and shipping methods.

However, without structured analysis, it can be difficult for management to understand:

- Which regions generate the highest sales and profit?
- Which product categories contribute most to revenue?
- Which customer segments generate the most sales?
- How do sales and profit change over time?
- Who are the highest-value customers?
- Which shipping methods are used most frequently?
- Which products generate the highest sales?
- How do product returns vary across categories?

This project analyses these areas to provide a consolidated view of business performance.

## 3. Project Objectives

1. Analyse overall sales and profitability.
2. Evaluate regional and category-wise performance.
3. Understand customer segment contribution and purchasing behaviour.
4. Examine monthly sales trends.
5. Identify top-performing customers and products.
6. Compare shipping mode performance.
7. Analyse returned orders and return rates.
8. Build dashboards and reports to communicate findings effectively.

## 4. Dataset Description

**Dataset:** Sample Superstore

The project uses two datasets:

| Dataset | Description |
|---|---|
| Orders | Retail transaction details, including sales, profit, quantity, customers, products, dates, regions and shipping information |
| Returns | Returned order information linked through Order ID |

**Working dataset:**
- Orders: 10,193 records
- Returns: 296 records

The Returns dataset identifies returned orders. It does not contain refund amounts, so refund-adjusted net sales are not calculated in this project.

## 5. Tools & Technologies

| Tool | Purpose |
|---|---|
| Microsoft Excel | Data analysis, PivotTables, KPI calculations and dashboard creation |
| MySQL | SQL queries, aggregations and business reporting |
| Python | Data manipulation, analysis and visualisation |
| Pandas | Data loading, preparation and analysis |
| Matplotlib | Charts and visual reporting |
| Power BI | Data modelling, DAX calculations and interactive dashboards |
| GitHub | Project version control and portfolio documentation |

## 6. Key Performance Indicators (KPIs)

The following KPIs are used to evaluate business performance:

| KPI | Calculation |
|---|---|
| Total Sales | Sum of Sales |
| Total Profit | Sum of Profit |
| Total Orders | Distinct count of Order ID |
| Total Customers | Distinct count of Customer ID |
| Total Quantity | Sum of Quantity |
| Average Order Value (AOV) | Total Sales / Total Orders |
| Profit Margin | (Total Profit / Total Sales) × 100 |
| Returned Orders | Distinct count of returned Order IDs |
| Return Rate | (Returned Orders / Total Orders) × 100 |

The five headline dashboard KPI cards are Total Sales, Total Profit, Total Orders, Total Customers and Total Quantity.

## 7. Business Analysis Performed

The project covers seven core business analysis areas:

### 1. Regional Performance
- Sales and profit comparison across regions.
- Identification of high- and low-performing regions.

### 2. Category & Sub-Category Performance
- Sales and profit analysis across product categories and sub-categories.
- Comparison of product category contributions.

### 3. Customer Segment Performance
- Sales and profit comparison across Consumer, Corporate and Home Office segments.

### 4. Monthly Sales & Profit Trend
- Analysis of sales and profit over time.
- Examination of monthly business performance.

### 5. Top 10 Customers
- Identification of the top 10 customers based on sales.
- Comparison of customer contributions.

### 6. Shipping Mode Performance
- Comparison of sales across shipping methods.
- Analysis of Standard Class, Second Class, First Class and Same Day shipping.

### 7. Top 10 Products
- Identification of the top 10 products based on sales.
- Comparison of product-level sales performance.

**Additional returns analysis:** Returned orders and return rates are also examined by category, region and sub-category.

## 8. Implementation Across Tools

### A. Microsoft Excel

Excel was used for:
- Data exploration and preparation.
- KPI calculations.
- PivotTable-based business analysis.
- Regional, category, segment and customer analysis.
- Monthly performance analysis.
- Interactive dashboard creation.

### B. MySQL

MySQL was used for:
- Importing Orders and Returns datasets.
- Writing SQL queries for business analysis.
- Aggregating sales, profit, orders and quantities.
- Analysing category, region, customer and shipping performance.
- Calculating KPIs and return rates.

### C. Python

Python was used for:
- Loading and analysing the datasets using Pandas.
- Calculating business KPIs.
- Generating category, regional, segment and monthly reports.
- Analysing customers, products, shipping and returns.
- Creating visualisations using Matplotlib.
- Exporting analysis results into CSV reports and PNG charts.

### D. Power BI

Power BI was used for:
- Importing Orders and Returns datasets.
- Creating a relationship between the datasets using Order ID.
- Creating DAX measures for business KPIs.
- Developing interactive report pages.

**Report Page 1 – Sales Performance**
- Five KPI cards.
- Sales by Region.
- Sales by Category.
- Monthly Sales Trend.
- Sales by Customer Segment.
- Top 10 Customers by Sales.

**Report Page 2 – Product & Operations**
- Sales by Shipping Mode.
- Top 10 Products by Sales.
- Return Rate by Category.

## 9. Repository Structure

```text
Retail-Sales-Business-Performance-Analytics/
│
├── Data/
│   ├── Orders_UTF8_clean.tsv
│   └── Returns.csv
│
├── Python_Outputs/
│   ├── 01_Regional_Sales.png
│   ├── 02_Category_Sales.png
│   ├── 03_Segment_Sales.png
│   ├── 04_Monthly_Sales.png
│   ├── 05_Top_Customers.png
│   ├── 06_Shipping_Mode.png
│   ├── 07_Top_Products.png
│   ├── 08_Sales_vs_Profit.png
│   ├── Category_Performance.csv
│   ├── Customer_Purchase_Summary.csv
│   ├── KPI_Summary.csv
│   ├── Monthly_Performance.csv
│   ├── Regional_Performance.csv
│   ├── Return_Rate_by_Category.csv
│   ├── Return_Rate_by_Region.csv
│   ├── Return_Rate_by_Subcategory.csv
│   ├── Segment_Performance.csv
│   ├── Shipping_Performance.csv
│   ├── Top_10_Customers.csv
│   └── Top_10_Products.csv
│
├── Project4_Retail_Sales_Analysis.pbix
├── Project4_Retail_Sales_Analysis.sql
├── retail_sales_analysis.py
└── README.md
```

## 10. Key Deliverables

- Excel analysis and dashboard.
- MySQL SQL analysis script.
- Python analysis script.
- Eight Python visualisations.
- Twelve CSV analysis reports.
- Two-page Power BI report.
- Complete project datasets and documentation.

## 11. Business Value

This analysis provides a structured view of retail business performance and can help management:

- Identify high-performing and underperforming regions.
- Understand product category and sub-category contributions.
- Recognise valuable customer segments and customers.
- Monitor sales trends over time.
- Compare shipping method usage.
- Identify products contributing most to sales.
- Monitor product return patterns.

## 12. Project Limitations

- The analysis is based on the available historical Sample Superstore dataset.
- Returned orders are identified through Order ID; refund amounts are not available.
- The analysis describes historical performance and does not establish causal relationships.
- The project does not include a live data refresh or deployed web application.

## 13. Skills Demonstrated

- Data Analysis
- Data Cleaning and Preparation
- Exploratory Data Analysis (EDA)
- Excel and PivotTables
- SQL and MySQL
- Python and Pandas
- Data Visualisation
- Power BI and DAX
- KPI Development
- Business Reporting
- Dashboard Development
- Business Problem-Solving

---

**Project Type:** End-to-End Data Analytics Project  
**Domain:** Retail & Business Analytics  
**Tools:** Excel | MySQL | Python | Power BI  
**Author:** Akhillesh Gammbhir
