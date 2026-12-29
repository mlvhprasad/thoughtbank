
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from backend.database import (
    create_tables,
    create_note,
    get_all_notes,
    get_note_by_id,
    update_note,
    delete_note,
    save_embedding
)

from backend.embeddings import generate_embedding
from backend.vector_store import rebuild_and_save_index
from backend.orchestrator import run_workflow


# Initialize database tables
create_tables()


# Initialize FastAPI application
app = FastAPI(
    title="ThoughtBank API",
    description="Your personal AI-powered knowledge assistant",
    version="1.0.0"
)


# Request models
class NoteCreate(BaseModel):
    title: str
    content: str


class NoteUpdate(BaseModel):
    title: str
    content: str


class QuestionRequest(BaseModel):
    question: str


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to ThoughtBank!",
        "status": "running"
    }


# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "ThoughtBank"
    }


# Create a new note
@app.post("/notes")
def save_note(note: NoteCreate):
    note_id = create_note(note.title, note.content)

    text = note.title + " " + note.content
    embedding = generate_embedding(text)

    save_embedding(note_id, embedding.tolist())
    rebuild_and_save_index()

    return {
        "message": "Note saved successfully",
        "note_id": note_id,
        "title": note.title
    }


# Get all notes
@app.get("/notes")
def list_notes():
    return get_all_notes()


# Get a specific note
@app.get("/notes/{note_id}")
def retrieve_note(note_id: int):
    note = get_note_by_id(note_id)

    if note is None:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    return note


# Update an existing note
@app.put("/notes/{note_id}")
def edit_note(note_id: int, note: NoteUpdate):
    updated = update_note(
        note_id,
        note.title,
        note.content
    )

    if not updated:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    text = note.title + " " + note.content
    embedding = generate_embedding(text)

    save_embedding(note_id, embedding.tolist())
    rebuild_and_save_index()

    return {
        "message": "Note updated successfully",
        "note_id": note_id
    }


# Delete a note
@app.delete("/notes/{note_id}")
def remove_note(note_id: int):
    deleted = delete_note(note_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    rebuild_and_save_index()

    return {
        "message": "Note deleted successfully",
        "note_id": note_id
    }


# Ask ThoughtBank a question using RAG
@app.post("/ask")
def ask_thoughtbank(request: QuestionRequest):
    result = run_workflow(request.question)
    return result
