select category, max(price) as max_price, min(price) as min_price
FROM products
group by category
