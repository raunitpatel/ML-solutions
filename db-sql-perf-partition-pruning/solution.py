SELECT COUNT(*) 
FROM events INDEXED BY idx_events_date
WHERE event_date >= '2024-03-01' AND event_date < '2024-04-01'
