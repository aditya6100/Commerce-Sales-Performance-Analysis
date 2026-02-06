-- SQL script for calculating Monthly Sales
-- This script aggregates sales data to find total revenue and order counts per month.

-- Assumed table name: sales

-- Calculate Monthly Sales Revenue and Total Orders
-- This query groups orders by month and year, and calculates key metrics.
SELECT
    EXTRACT(YEAR FROM order_date) AS sales_year,
    EXTRACT(MONTH FROM order_date) AS sales_month,
    TO_CHAR(order_date, 'YYYY-MM') AS year_month, -- For easier sorting and display
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(revenue) AS total_revenue,
    AVG(revenue) AS average_order_value
FROM
    sales
GROUP BY
    sales_year,
    sales_month,
    year_month
ORDER BY
    year_month;

-- End of Monthly Sales Script
