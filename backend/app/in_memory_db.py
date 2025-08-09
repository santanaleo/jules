from typing import List
from . import schemas

# A very simple in-memory database
db_clients: List[schemas.Client] = []
_next_id = 1

def get_next_id():
    global _next_id
    new_id = _next_id
    _next_id += 1
    return new_id
