CREATE TABLE sales (
    sale_id INTEGER PRIMARY KEY,
    product TEXT,
    category TEXT,
    amount REAL,
    quantity INTEGER
);

INSERT INTO sales VALUES
(1, 'Laptop', 'Electronics', 50000, 2),
(2, 'Mobile', 'Electronics', 20000, 3),
(3, 'Chair', 'Furniture', 5000, 5),
(4, 'Table', 'Furniture', 12000, 2),
(5, 'Headphones', 'Electronics', 3000, 4),
(6, 'Desk', 'Furniture', 15000, 1),
(7, 'Tablet', 'Electronics', 25000, 2),
(8, 'Sofa', 'Furniture', 40000, 1);
-- Day 4: Subqueries and CTEs

-- 1. Non-correlated Subquery

SELECT *
FROM sales
WHERE amount > (
    SELECT AVG(amount)
    FROM sales
);
-- 2. Correlated Subquery

SELECT s1.*
FROM sales s1
WHERE amount > (
    SELECT AVG(s2.amount)
    FROM sales s2
    WHERE s2.category = s1.category
);
-- 3. CTE (Common Table Expression)

WITH sales_summary AS (
    SELECT category, AVG(amount) AS avg_sales
    FROM sales
    GROUP BY category
)
SELECT *
FROM sales_summary;
-- 4. Chained CTEs

WITH category_sales AS (
    SELECT category, SUM(amount) AS total_sales
    FROM sales
    GROUP BY category
),
high_sales AS (
    SELECT *
    FROM category_sales
    WHERE total_sales > 30000
)
SELECT *
FROM high_sales;
-- Cynaris Week 4 Day SQL Practice
