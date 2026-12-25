select user_id, count(*) as order_count
from orders
GROUP BY user_id
