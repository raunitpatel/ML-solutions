select u.id AS user_id, o.product, u.name
from users AS u
inner join orders AS o on o.user_id = u.id
