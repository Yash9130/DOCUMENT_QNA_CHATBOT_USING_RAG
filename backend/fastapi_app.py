from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel
from typing import List
import os
import shutil

from config import UPLOAD_DIR
from document_load import load_documents
from splitter import text_splitter
from vector_db import (
    add_documents,
    reset_collection,
    get_collection_count
)
from rag_app import ask_llm

# ==========================================
# FastAPI App
# ==========================================

app = FastAPI(
    title="Enterprise Knowledge Assistant",
    version="1.0"
)

os.makedirs(UPLOAD_DIR, exist_ok=True)


# ==========================================
# Models
# ==========================================

class QueryRequest(BaseModel):
    question: str


class QueryResponse(BaseModel):
    answer: str
    sources: list


# ==========================================
# Home
# ==========================================

@app.get("/")
def home():

    return {
        "message": "Enterprise Knowledge Assistant API Running"
    }


# ==========================================
# Upload Documents
# ==========================================

@app.post("/upload")
async def upload_documents(
    files: List[UploadFile] = File(...)
):

    try:

        # --------------------------------------
        # Delete Old Chroma Embeddings
        # --------------------------------------

        reset_collection()

        # --------------------------------------
        # Delete Old Uploaded Files
        # --------------------------------------

        if os.path.exists(UPLOAD_DIR):
            shutil.rmtree(UPLOAD_DIR)

        os.makedirs(UPLOAD_DIR, exist_ok=True)

        # --------------------------------------
        # Save Uploaded Files
        # --------------------------------------

        saved_files = []

        for file in files:

            file_path = os.path.join(
                UPLOAD_DIR,
                file.filename
            )

            with open(file_path, "wb") as f:
                f.write(await file.read())

            saved_files.append(file_path)

        # --------------------------------------
        # Load Documents
        # --------------------------------------

        documents = load_documents(saved_files)

        # --------------------------------------
        # Split Documents
        # --------------------------------------

        chunks = text_splitter(documents)

        # --------------------------------------
        # Store Embeddings
        # --------------------------------------

        add_documents(chunks)

        return {

            "message": "Documents uploaded successfully.",

            "documents_uploaded": len(saved_files),

            "chunks_added": len(chunks),

            "total_chunks": get_collection_count()

        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


# ==========================================
# Ask Question
# ==========================================

@app.post(
    "/ask",
    response_model=QueryResponse
)
def ask_question(request: QueryRequest):

    try:

        result = ask_llm(request.question)

        return QueryResponse(

            answer=result["answer"],

            sources=result["sources"]

        )

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


# ==========================================
# Statistics
# ==========================================

@app.get("/stats")
def stats():

    return {

        "total_chunks": get_collection_count()

    }