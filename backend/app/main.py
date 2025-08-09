from fastapi import FastAPI, HTTPException

from . import crud, schemas

app = FastAPI()

@app.post("/clients/", response_model=schemas.Client)
def create_client(client: schemas.ClientCreate):
    db_client = crud.get_client_by_email(email=client.email)
    if db_client:
        raise HTTPException(status_code=400, detail="Email already registered")
    return crud.create_client(client=client)

@app.get("/clients/", response_model=list[schemas.Client])
def read_clients(skip: int = 0, limit: int = 100):
    clients = crud.get_clients(skip=skip, limit=limit)
    return clients

@app.get("/clients/{client_id}", response_model=schemas.Client)
def read_client(client_id: int):
    db_client = crud.get_client(client_id=client_id)
    if db_client is None:
        raise HTTPException(status_code=404, detail="Client not found")
    return db_client

@app.get("/")
def read_root():
    return {"message": "Hello from Hand On API"}
