SELECT 
  status,
  COUNT(*) as row_count,
  ROUND(1.0 * COUNT(*) / (SELECT COUNT(*) FROM ORDERS),3) as selectivity,
  CASE
    WHEN ROUND(1.0 * COUNT(*) / (SELECT COUNT(*) FROM ORDERS),3) < 0.15 THEN 1
    ELSE 0
  END AS use_index
FROM orders
GROUP BY status
ORDER BY status
