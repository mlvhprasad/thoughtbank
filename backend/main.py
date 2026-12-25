from backend.database import create_tables

create_tables()

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from backend.database import (
    create_tables,
    create_note,
    get_all_notes,
    get_note_by_id,
    update_note,
    delete_note
)

app = FastAPI(
    title="ThoughtBank API",
    description="Your personal AI-powered knowledge assistant",
    version="1.0.0"
)

create_tables()


class NoteCreate(BaseModel):
    title: str
    content: str


@app.get("/")
def home():
    return {
        "message": "Welcome to ThoughtBank!",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "ThoughtBank"
    }


@app.post("/notes")
def save_note(note: NoteCreate):
    note_id = create_note(note.title, note.content)

    return {
        "message": "Note saved successfully",
        "note_id": note_id,
        "title": note.title
    }


@app.get("/notes")
def list_notes():
    return get_all_notes()
@app.get("/notes/{note_id}")
def retrieve_note(note_id: int):
    note = get_note_by_id(note_id)

    if note is None:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    return note

class NoteUpdate(BaseModel):
    title: str
    content: str


@app.put("/notes/{note_id}")
def edit_note(note_id: int, note: NoteUpdate):
    updated = update_note(note_id, note.title, note.content)

    if not updated:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    return {
        "message": "Note updated successfully",
        "note_id": note_id
    }

@app.delete("/notes/{note_id}")
def remove_note(note_id: int):
    deleted = delete_note(note_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    return {
        "message": "Note deleted successfully",
        "note_id": note_id
    }