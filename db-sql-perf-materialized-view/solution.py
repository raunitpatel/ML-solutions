CREATE TABLE sales_by_region AS
SELECT region,sum(amount) as total_amount, count(*) as order_count
FROM sales
GROUP BY region;
SELECT * 
FROM sales_by_region
ORDER BY region;
