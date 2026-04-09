from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import tempfile
import os

from Backend.ingestion.chunker import chunk_pdf
from Backend.ingestion.embedder import embed_chunks
from Backend.ingestion.pdf_reader import extract_text_by_page

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class QuestionRequest(BaseModel):
    question: str
    source: str = None

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        content = await file.read()
        tmp.write(content)
        tmp_path = tmp.name
    
    pages = extract_text_by_page(tmp_path)

    chunk = chunk_pdf(pages, source=file.filename)

    embed_chunks(chunk)

    os.remove(tmp_path)

    return {"message": "PDF berhasil di upload dan diproses.", "total_chunks": len(chunk)}

@app.post("/ask")
async def ask_question(request: QuestionRequest):
    from Backend.rag_pipeline.pipeline import ask
    jawaban = ask(request.question, source=request.source)
    return {"Jawaban dari ScholarMind": jawaban}

    