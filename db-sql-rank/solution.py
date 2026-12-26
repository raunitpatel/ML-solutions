SELECT name, region, age, RANK () OVER (PARTITION BY region ORDER BY age DESC) as age_rank
FROM users
