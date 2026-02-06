-- SQL script for analyzing Regional Performance
-- This script aggregates sales data by region to evaluate performance.

-- Assumed table name: sales

-- 1. Regional Sales Summary
-- This query calculates total revenue, number of orders, and average order value for each region.
SELECT
    region,
    SUM(revenue) AS total_revenue,
    COUNT(DISTINCT order_id) AS total_orders,
    AVG(revenue) AS average_order_value,
    SUM(quantity) AS total_quantity_sold
FROM
    sales
GROUP BY
    region
ORDER BY
    total_revenue DESC;

-- 2. Monthly Sales by Region
-- This query shows the sales trend for each region over time.
SELECT
    TO_CHAR(order_date, 'YYYY-MM') AS year_month,
    region,
    SUM(revenue) AS total_revenue
FROM
    sales
GROUP BY
    year_month,
    region
ORDER BY
    year_month,
    region;

-- 3. Top-performing Category in each Region
-- This query identifies which category generates the most revenue in each region.
WITH RegionalCategorySales AS (
    SELECT
        region,
        category,
        SUM(revenue) AS total_revenue,
        ROW_NUMBER() OVER(PARTITION BY region ORDER BY SUM(revenue) DESC) as rank_in_region
    FROM
        sales
    GROUP BY
        region,
        category
)
SELECT
    region,
    category,
    total_revenue
FROM
    RegionalCategorySales
WHERE
    rank_in_region = 1
ORDER BY
    total_revenue DESC;

-- End of Regional Performance Script
