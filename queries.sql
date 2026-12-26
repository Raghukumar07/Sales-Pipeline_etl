-- Sales by month
SELECT substr(order_date, 1, 7) AS month, SUM(amount) FROM fact_sales
GROUP BY month ORDER BY month;

-- Top 3 products by sales
SELECT p.name, SUM(f.amount) AS total FROM fact_sales f
JOIN dim_product p ON p.product_id = f.product_id
GROUP BY p.product_id ORDER BY total DESC LIMIT 3;

-- Sales by city
SELECT c.city, SUM(f.amount) AS total FROM fact_sales f
JOIN dim_customer c ON c.customer_id = f.customer_id
GROUP BY c.city ORDER BY total DESC;
