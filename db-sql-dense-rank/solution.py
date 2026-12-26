SELECT name, score,  DENSE_RANK() OVER (ORDER BY score DESC) as score_rank
FROM scores
