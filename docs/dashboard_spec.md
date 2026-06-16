# Power BI Dashboard Specification

## Page 1: Executive Overview

Purpose: Give a hiring manager or business stakeholder a fast view of retail performance.

Visuals:

- KPI cards: Total Revenue, Total Orders, Average Order Value, Average Review Rating
- Bar chart: Revenue by Category
- Column chart: Revenue by Season
- Map or bar chart: Top 10 Locations by Revenue
- Donut chart: Revenue Share by Subscription Status
- Slicers: Gender, Season, Category, Repeat Segment

## Page 2: Customer Segments

Purpose: Show ability to analyze customer groups and buying behavior.

Visuals:

- Bar chart: Revenue by Age Band
- Bar chart: Revenue by Repeat Segment
- Matrix: Repeat Segment x Category with Total Revenue and Average Order Value
- KPI cards: Subscription Rate, Discount or Promo Rate, High Repeat Revenue Share
- Scatter plot: Previous Purchases vs Purchase Amount, colored by Repeat Segment

## Page 3: Product and Channel Insights

Purpose: Identify product/category and channel patterns.

Visuals:

- Bar chart: Top Items by Revenue
- Stacked bar chart: Category by Payment Method
- Bar chart: Revenue by Shipping Type
- Table: Category, Orders, Revenue, AOV, Average Rating
- Slicer: Payment Method

## Suggested Theme

- Background: white or very light gray
- Main accent: dark teal or Power BI blue
- Secondary accent: muted amber for promotion/discount metrics
- KPI cards: compact and aligned at the top

## Build Notes

1. Import `data/processed/customer_shopping_clean.csv`.
2. Confirm boolean columns are imported as True/False.
3. Create the measures in `dax/measures.dax`.
4. Use `purchase_amount` as currency with USD formatting.
5. Use `review_rating` with one decimal place.
6. Hide technical columns from report view if desired: `order_id`, raw boolean flags, and helper segmentation fields after they are used in measures/slicers.
7. Keep `review_rating_missing` available for a small data quality note if you want to show cleaning decisions.
