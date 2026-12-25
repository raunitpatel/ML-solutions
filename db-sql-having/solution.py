select user_id, count(*) as order_count
from orders
GROUP BY user_id
HAVING order_count > 1
