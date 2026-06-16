# Power BI Customer Shopping Dashboard

A Power BI-ready retail analytics project built from a customer shopping behavior dataset. The project prepares clean data, validates it with PostgreSQL, defines business SQL queries, provides reusable DAX measures, and documents a three-page Power BI dashboard design.

## Project Goals

- Build a portfolio-ready Power BI retail dashboard.
- Clean and enrich customer shopping data for BI analysis.
- Create SQL queries that validate business insights before visualization.
- Define reusable DAX measures for KPIs, segmentation, ranking, and data quality.
- Document a dashboard layout that can be rebuilt in Power BI Desktop.

## Source Data

The dataset is based on the GitHub project [`customer-trends-data-analysis-SQL-Python-PowerBI`](https://github.com/amlanmohanty1/customer-trends-data-analysis-SQL-Python-PowerBI), which includes a customer shopping behavior CSV and a Power BI dashboard workflow.

The cleaned dataset contains:

- 3,900 orders
- 3,900 customers
- 4 product categories
- 50 locations
- total revenue of 233,081 USD
- average order value of 59.76 USD
- average review rating of 3.75

## Tech Stack

- Power BI
- DAX
- Python / pandas
- PostgreSQL
- SQL
- CSV data modeling

## Repository Structure

```text
.
├── data/
│   ├── raw/
│   │   └── customer_shopping_behavior.csv
│   └── processed/
│       └── customer_shopping_clean.csv
├── dax/
│   └── measures.dax
├── docs/
│   └── dashboard_spec.md
├── outputs/
│   ├── kpi_summary.csv
│   ├── revenue_by_age_band.csv
│   ├── revenue_by_category.csv
│   ├── revenue_by_location.csv
│   ├── revenue_by_payment_method.csv
│   ├── revenue_by_repeat_segment.csv
│   └── revenue_by_season.csv
├── scripts/
│   └── prepare_data.py
└── sql/
    ├── analysis_queries.sql
    ├── load_data.sql
    └── schema.sql
```

## Data Preparation

`scripts/prepare_data.py` creates a Power BI-ready table and adds derived fields:

- `age_band`
- `repeat_segment`
- `has_discount_or_promo`
- `review_rating_missing`
- cleaned boolean columns for subscription, discount, and promo usage

Missing review ratings are flagged and imputed with the dataset average so KPI cards and charts stay complete while preserving a data quality indicator.

## How To Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Prepare the clean Power BI dataset:

```bash
python scripts/prepare_data.py
```

Optional PostgreSQL validation:

```bash
createdb powerbi_customer
psql -d powerbi_customer -f sql/schema.sql
psql -d powerbi_customer -f sql/load_data.sql
psql -d powerbi_customer -f sql/analysis_queries.sql
```

## Power BI Build Steps

1. Open Power BI Desktop.
2. Import `data/processed/customer_shopping_clean.csv`.
3. Set `purchase_amount` to currency.
4. Set `review_rating` to one decimal place.
5. Confirm boolean columns import as True/False.
6. Create measures from `dax/measures.dax`.
7. Build the dashboard pages from `docs/dashboard_spec.md`.
8. Save the report as `powerbi_customer_shopping_dashboard.pbix` in this folder.

## Dashboard Pages

The dashboard specification includes three pages:

- Executive Overview
- Customer Segments
- Product and Channel Insights

Suggested visuals include KPI cards, category revenue bars, seasonal revenue columns, top-location rankings, subscription revenue share, repeat customer segmentation, and discount/promo impact.

## Core DAX Measures

The project includes DAX for:

- Total Revenue
- Total Orders
- Total Customers
- Average Order Value
- Average Review Rating
- Subscription Rate
- Discount or Promo Rate
- Subscriber Revenue Share
- Category Revenue Rank
- Location Revenue Rank
- Revenue Share
- High Repeat Revenue Share
- Missing Review Rating Rate

## Example Insights

- Clothing is the largest category by revenue.
- Fall has the highest seasonal revenue.
- Montana, Illinois, and California are among the top revenue locations.
- Discount or promo orders account for roughly 43% of all orders.
- Subscribers represent roughly 27% of customers.

## Portfolio Summary

Built a Power BI-ready customer shopping analytics project using Python, SQL, DAX, and retail transaction data. Cleaned and enriched 3,900 customer orders, validated KPIs with PostgreSQL, designed reusable DAX measures, and specified a multi-page dashboard covering revenue performance, customer segmentation, product trends, subscription behavior, and discount impact.
