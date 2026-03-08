import os

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from uuid import uuid4

from . import db
from .extraction import extract_fields
from .fsm import is_valid_transition, STATUSES
from .notifications import dispatch_status_change
from .chatbot import handle_message

app = FastAPI(title="YOUVISA Sprint 3")
BASE_DIR = os.path.dirname(__file__)
STATIC_DIR = os.path.join(BASE_DIR, "static")
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


class CreateProcessRequest(BaseModel):
    process_id: str | None = None


class TransitionRequest(BaseModel):
    to_status: str
    event: str


class ChatbotRequest(BaseModel):
    session_id: str
    message: str
    process_id: str | None = None


class DocumentExtractRequest(BaseModel):
    text: str


@app.on_event("startup")
def _startup() -> None:
    db.init_db()


@app.get("/health")
def health():
    return {"ok": True}


@app.get("/")
def root():
    return FileResponse(os.path.join(STATIC_DIR, "index.html"))


@app.post("/processes")
def create_process(body: CreateProcessRequest):
    process_id = body.process_id or str(uuid4())
    db.create_process(process_id, "received")
    return {"process_id": process_id, "status": "received"}


@app.get("/processes/{process_id}")
def get_process(process_id: str):
    row = db.get_process(process_id)
    if not row:
        raise HTTPException(status_code=404, detail="Process not found")
    return {"process_id": row["process_id"], "status": row["status"], "updated_at": row["updated_at"]}


@app.post("/processes/{process_id}/transition")
def transition(process_id: str, body: TransitionRequest):
    if body.to_status not in STATUSES:
        raise HTTPException(status_code=400, detail="Invalid status")

    row = db.get_process(process_id)
    if not row:
        raise HTTPException(status_code=404, detail="Process not found")

    from_status = row["status"]
    if not is_valid_transition(from_status, body.to_status):
        raise HTTPException(status_code=400, detail="Invalid transition")

    db.update_status(process_id, from_status, body.to_status, body.event)
    dispatch_status_change(process_id, body.to_status)

    return {"process_id": process_id, "from_status": from_status, "to_status": body.to_status}


@app.get("/processes/{process_id}/history")
def history(process_id: str):
    rows = db.list_history(process_id)
    return [
        {
            "process_id": r["process_id"],
            "from_status": r["from_status"],
            "to_status": r["to_status"],
            "event": r["event"],
            "created_at": r["created_at"],
        }
        for r in rows
    ]


@app.post("/chatbot")
def chatbot(body: ChatbotRequest):
    response = handle_message(body.session_id, body.message, body.process_id)
    return {"response": response}


@app.post("/documents/extract")
def extract_document(body: DocumentExtractRequest):
    return extract_fields(body.text)
