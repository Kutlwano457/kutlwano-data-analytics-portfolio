
-- FOOD YUM: DATA ANALYSIS
-- Database: PostgreSQL

-- 1. View all customers
SELECT *
FROM customers;

-- 2. View all products
SELECT *
FROM products;

-- 3. Find products costing more than R30
SELECT product_name, category, unit_price
FROM products
WHERE unit_price > 30
ORDER BY unit_price DESC;

-- 4. Count the total number of customers
SELECT COUNT(*) AS total_customers
FROM customers;

-- 5. Calculate total revenue
SELECT
    SUM(quantity * unit_price) AS total_revenue
FROM order_items;

-- 6. Calculate revenue by product
SELECT
    p.product_name,
    SUM(oi.quantity * oi.unit_price) AS revenue
FROM order_items oi
JOIN products p
    ON oi.product_id = p.product_id
GROUP BY p.product_name
ORDER BY revenue DESC;

-- 7. Calculate revenue by product category
SELECT
    p.category,
    SUM(oi.quantity * oi.unit_price) AS revenue
FROM order_items oi
JOIN products p
    ON oi.product_id = p.product_id
GROUP BY p.category
ORDER BY revenue DESC;
