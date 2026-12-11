-- CYNARIS INTERNSHIP - DAY 3
-- Aggregate Functions and GROUP BY

CREATE TABLE sales (
    id INTEGER,
    product TEXT,
    category TEXT,
    region TEXT,
    amount INTEGER
);

INSERT INTO sales VALUES
(1, 'Laptop', 'Electronics', 'North', 50000),
(2, 'Mobile', 'Electronics', 'South', 20000),
(3, 'Chair', 'Furniture', 'North', 5000),
(4, 'Table', 'Furniture', 'South', 10000),
(5, 'Headphones', 'Electronics', 'East', 3000),
(6, 'Desk', 'Furniture', 'East', 7000);

-- 1. COUNT
SELECT COUNT(*) FROM sales;

-- 2. SUM
SELECT SUM(amount) FROM sales;

-- 3. AVG
SELECT AVG(amount) FROM sales;

-- 4. MAX
SELECT MAX(amount) FROM sales;

-- 5. MIN
SELECT MIN(amount) FROM sales;

-- 6. GROUP BY REGION
SELECT region, SUM(amount)
FROM sales
GROUP BY region;

-- 7. GROUP BY CATEGORY
SELECT category, SUM(amount)
FROM sales
GROUP BY category;

-- 8. GROUP BY PRODUCT
SELECT product, amount
FROM sales
GROUP BY product, amount;

-- 9. HAVING
SELECT region, SUM(amount)
FROM sales
GROUP BY region
HAVING SUM(amount) > 10000;

-- 10. WINDOW FUNCTION
SELECT product, amount,
SUM(amount) OVER() AS total_sales
FROM sales;
