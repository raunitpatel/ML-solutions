SELECT user_id, event, LEAD(event) OVER (PARTITION BY user_id ORDER BY ts) as next_event
from events
