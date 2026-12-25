select u.id , u.name, count(o.user_id) as order_count
from users AS u
left join orders AS o on o.user_id = u.id
GROUP BY  u.id
