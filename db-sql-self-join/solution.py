Select e.name as employee, m.name as manager
from employees AS e
INNER JOIN employees AS m on m.id = e.manager_id
