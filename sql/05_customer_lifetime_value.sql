-- SQL script for Customer Lifetime Value (CLV)
-- This script calculates a simplified Customer Lifetime Value.

-- Assumed table name: sales

-- Customer Lifetime Value (CLV) Calculation
-- This query provides the components needed for a historical CLV calculation.
-- CLV = (Average Order Value) x (Purchase Frequency) x (Customer Lifetime)

-- For this project, we'll calculate:
-- 1. Average Order Value (AOV) per customer
-- 2. Purchase Frequency per customer
-- 3. Total revenue per customer (a proxy for historical CLV)

WITH CustomerMetrics AS (
    SELECT
        customer_id,
        COUNT(DISTINCT order_id) AS total_orders,
        SUM(revenue) AS total_revenue,
        MIN(order_date) AS first_purchase_date,
        MAX(order_date) AS last_purchase_date,
        -- Calculate the number of days between the first and last purchase
        (MAX(order_date) - MIN(order_date)) AS customer_lifespan_days
    FROM
        sales
    GROUP BY
        customer_id
)
SELECT
    cm.customer_id,
    cm.total_revenue,
    cm.total_orders,
    -- Average Order Value (AOV)
    (cm.total_revenue / cm.total_orders) AS average_order_value,
    -- Purchase Frequency (how many orders per year)
    -- We add 1 to lifespan to avoid division by zero for single-purchase customers
    (cm.total_orders::float / NULLIF((cm.customer_lifespan_days / 365.0), 0)) AS purchase_frequency_per_year,
    cm.first_purchase_date,
    cm.last_purchase_date,
    cm.customer_lifespan_days
FROM
    CustomerMetrics cm
ORDER BY
    total_revenue DESC;


-- Simplified CLV - Just total revenue per customer
-- This is often used as a direct measure of historical value.
SELECT
    customer_id,
    SUM(revenue) AS historical_clv,
    COUNT(DISTINCT order_id) as number_of_purchases
FROM
    sales
GROUP BY
    customer_id
ORDER BY
    historical_clv DESC
LIMIT 100; -- Limiting for brevity

-- End of Customer Lifetime Value Script
