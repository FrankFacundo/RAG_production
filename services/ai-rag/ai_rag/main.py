import logging
import os
from pathlib import Path
from pprint import pprint
from typing import Dict

import uvicorn
from fastapi import Depends, FastAPI, HTTPException, Request
from fastapi.responses import FileResponse, Response
from pydantic import BaseModel

from ai_rag.constants import DEFAULT_DEVICE_TYPE
from ai_rag.my_files import MyFiles
from ai_rag.retriever.retriever import Retriever
from ai_rag.vectordb.ingest import ingest

API_KEY = os.getenv("SERVICE_RAG__API_KEY")

app = FastAPI(title="RAG Service")

retriever = Retriever(DEFAULT_DEVICE_TYPE)
my_files = MyFiles()


class PredictPayload(BaseModel):
    prompt: str


class RelevantContextResponse(BaseModel):
    page_content: str
    matadata: Dict[str, str]


@app.get("/")
def health_check():
    return Response(content="OK", status_code=200)


def verify_token(req: Request):
    token = req.headers.get("Authorization")
    if token != API_KEY:
        raise HTTPException(status_code=401, detail="Unauthorized")
    return True


@app.post("/get_relevant_context")
def get_relevant_context(
    payload: PredictPayload, authorized: bool = Depends(verify_token)
):
    relevant_documents = retriever.get_relevant_documents(payload.prompt)
    pprint(relevant_documents)
    return relevant_documents


@app.get("/get_documents_metadata")
def get_documents_metadata(authorized: bool = Depends(verify_token)):
    docs_structure = my_files.get_docs_structure()
    return docs_structure


@app.get("/download/{file_path:path}")
async def download_file(file_path: str, authorized: bool = Depends(verify_token)):
    file_path = os.path.join(my_files.pathdir_docs, file_path)
    file_location = Path(file_path)
    if not file_location.exists() or not file_location.is_file():
        raise HTTPException(status_code=404, detail="File not found")
    return FileResponse(file_location)


@app.get("/update_database")
def update_database(authorized: bool = Depends(verify_token)):
    ingest(DEFAULT_DEVICE_TYPE)
    logging.info("End of update.")
    return True


@app.get("/get_ids")
def get_ids(authorized: bool = Depends(verify_token)):
    ids = retriever.get_ids()
    return ids


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=40001)
