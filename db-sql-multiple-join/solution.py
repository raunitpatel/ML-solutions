SELECT u.name as user_name, p.name as product_name, o.quantity
FROM orders o 
join users u on u.id = o.user_id
join products p on p.id = o.product_id
