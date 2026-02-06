-- SQL script for identifying Top Products
-- This script finds the best-selling products based on revenue and quantity.

-- Assumed table name: sales

-- 1. Top 10 Products by Total Revenue
-- This query ranks products by the total revenue they have generated.
SELECT
    product_name,
    category,
    SUM(revenue) AS total_revenue,
    SUM(quantity) AS total_quantity_sold
FROM
    sales
GROUP BY
    product_name,
    category
ORDER BY
    total_revenue DESC
LIMIT 10;

-- 2. Top 10 Products by Total Quantity Sold
-- This query ranks products by the total number of units sold.
SELECT
    product_name,
    category,
    SUM(quantity) AS total_quantity_sold,
    SUM(revenue) AS total_revenue
FROM
    sales
GROUP BY
    product_name,
    category
ORDER BY
    total_quantity_sold DESC
LIMIT 10;

-- 3. Top Products within each Category (by Revenue)
-- This query uses a window function to find the top 3 products in each category.
WITH RankedProducts AS (
    SELECT
        category,
        product_name,
        SUM(revenue) AS total_revenue,
        ROW_NUMBER() OVER(PARTITION BY category ORDER BY SUM(revenue) DESC) as rank_in_category
    FROM
        sales
    GROUP BY
        category,
        product_name
)
SELECT
    category,
    product_name,
    total_revenue
FROM
    RankedProducts
WHERE
    rank_in_category <= 3
ORDER BY
    category,
    total_revenue DESC;

-- End of Top Products Script
