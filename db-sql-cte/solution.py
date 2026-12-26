WITH average_salary as (
  SELECT avg(salary) as average, department
  FROM employees
  GROUP BY department
)

SELECT e.name, e.department, e.salary
FROM employees  AS e
INNER JOIN average_salary AS a  ON a.department = e.department
WHERE e.salary > a.average
