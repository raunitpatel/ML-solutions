SELECT name, age, ROW_NUMBER() OVER (ORDER BY age, id) as row_num
from users
