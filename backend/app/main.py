from fastapi import FastAPI, HTTPException, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional
from dotenv import load_dotenv

from . import crud, schemas, gemini_service

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    """
    Uploads a file to be used in Gemini chat.
    Returns the Gemini file identifier.
    """
    gemini_file = gemini_service.upload_file_to_gemini(file)
    return {"filename": gemini_file.name, "display_name": gemini_file.display_name}

@app.post("/chat")
async def chat(message: str = Form(...), file_name: Optional[str] = Form(None)):
    """
    Chat with Gemini, optionally context-aware of a file (by Gemini file name).
    """
    response = gemini_service.chat_with_gemini(message, file_name)
    return {"response": response}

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
