SELECT status, COUNT(*) as row_count, ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) from orders),1) as pct 
FROM orders
GROUP BY status
ORDER BY row_count DESC, status;
