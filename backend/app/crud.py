from . import schemas
from . import in_memory_db

def get_client(client_id: int):
    return next((c for c in in_memory_db.db_clients if c.id == client_id), None)

def get_client_by_email(email: str):
    return next((c for c in in_memory_db.db_clients if c.email == email), None)

def get_clients(skip: int = 0, limit: int = 100):
    return in_memory_db.db_clients[skip: skip + limit]

def create_client(client: schemas.ClientCreate):
    new_id = in_memory_db.get_next_id()
    db_client = schemas.Client(id=new_id, **client.model_dump())
    in_memory_db.db_clients.append(db_client)
    return db_client
