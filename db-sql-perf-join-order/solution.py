SELECT customers.name 
FROM regions 
CROSS JOIN customers INDEXED BY idx_customers_region ON regions.id = customers.region_id
WHERE regions.name = 'EU'
