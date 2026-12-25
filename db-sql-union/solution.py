SELECT id, name, email
from users
UNION
SELECT id, name, email
from archive_users
