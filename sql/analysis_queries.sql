-- KPI summary.
SELECT
    COUNT(*) AS orders,
    COUNT(DISTINCT customer_id) AS customers,
    SUM(purchase_amount) AS total_revenue,
    ROUND(AVG(purchase_amount), 2) AS average_order_value,
    ROUND(AVG(review_rating), 2) AS average_review_rating,
    ROUND(AVG(subscription_status::int), 4) AS subscription_rate,
    ROUND(AVG(has_discount_or_promo::int), 4) AS discount_or_promo_rate
FROM customer_shopping;

-- Revenue by category.
SELECT
    category,
    COUNT(*) AS orders,
    SUM(purchase_amount) AS revenue,
    ROUND(AVG(purchase_amount), 2) AS average_order_value,
    ROUND(AVG(review_rating), 2) AS average_rating
FROM customer_shopping
GROUP BY category
ORDER BY revenue DESC;

-- Revenue by season.
SELECT
    season,
    COUNT(*) AS orders,
    SUM(purchase_amount) AS revenue,
    ROUND(AVG(purchase_amount), 2) AS average_order_value
FROM customer_shopping
GROUP BY season
ORDER BY revenue DESC;

-- Customer repeat segment performance.
SELECT
    repeat_segment,
    COUNT(*) AS orders,
    SUM(purchase_amount) AS revenue,
    ROUND(AVG(previous_purchases), 2) AS avg_previous_purchases,
    ROUND(AVG(review_rating), 2) AS average_rating
FROM customer_shopping
GROUP BY repeat_segment
ORDER BY revenue DESC;

-- Top 10 locations by revenue.
SELECT
    location,
    COUNT(*) AS orders,
    SUM(purchase_amount) AS revenue
FROM customer_shopping
GROUP BY location
ORDER BY revenue DESC
LIMIT 10;

-- Discount / promo impact.
SELECT
    has_discount_or_promo,
    COUNT(*) AS orders,
    SUM(purchase_amount) AS revenue,
    ROUND(AVG(purchase_amount), 2) AS average_order_value
FROM customer_shopping
GROUP BY has_discount_or_promo
ORDER BY has_discount_or_promo DESC;
