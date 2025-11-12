from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.responses import Response
from weasyprint import HTML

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

@app.post("/convert/html-to-pdf/")
async def convert_html_to_pdf(file: UploadFile = File(...)):
    if file.content_type != "text/html":
        raise HTTPException(status_code=400, detail="Invalid file type. Please upload an HTML file.")

    html_content = await file.read()
    pdf = HTML(string=html_content.decode("utf-8")).write_pdf()

    return Response(content=pdf, media_type="application/pdf", headers={"Content-Disposition": "attachment; filename=converted.pdf"})
