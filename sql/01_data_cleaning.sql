-- SQL script for Data Cleaning
-- This script checks for and handles data quality issues.

-- Assumed table name: sales
-- The CSV file 'ecommerce_data.csv' should be imported into a table named 'sales'.

-- 1. Check for NULL values in key columns
-- These queries will return rows that have NULLs in important columns.
SELECT * FROM sales WHERE order_id IS NULL;
SELECT * FROM sales WHERE customer_id IS NULL;
SELECT * FROM sales WHERE product_id IS NULL;
SELECT * FROM sales WHERE order_date IS NULL;
SELECT * FROM sales WHERE revenue IS NULL;

-- 2. Check for duplicate order_ids
-- This query identifies if there are any duplicate order IDs, which should be unique.
SELECT order_id, COUNT(*)
FROM sales
GROUP BY order_id
HAVING COUNT(*) > 1;

-- 3. Check for inconsistencies in revenue and quantity
-- Revenue should not be negative, and quantity should be positive.
SELECT * FROM sales WHERE revenue <= 0;
SELECT * FROM sales WHERE quantity <= 0;

-- 4. Check for date inconsistencies
-- The order date should not be before the customer signup date.
SELECT * FROM sales WHERE order_date < customer_signup_date;

-- 5. Trim whitespace from categorical columns (if necessary)
-- This is a preventative measure.
UPDATE sales
SET
    category = TRIM(category),
    product_name = TRIM(product_name),
    region = TRIM(region);

-- Note: In a real-world scenario, you might create a new cleaned table
-- or directly delete/update the rows with issues. For this project, these
-- SELECT statements are for identification purposes.
-- Example of removing duplicates (use with caution):
/*
WITH Duplicates AS (
    SELECT *,
           ROW_NUMBER() OVER(PARTITION BY order_id ORDER BY order_date) as rn
    FROM sales
)
DELETE FROM Duplicates WHERE rn > 1;
*/

-- End of Data Cleaning Script
