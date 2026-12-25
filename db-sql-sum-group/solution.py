SELECT region, SUM(amount) as total_revenue
FROM sales
GROUP BY region
