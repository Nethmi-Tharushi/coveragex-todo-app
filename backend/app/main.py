from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List

from . import models, schemas, crud
from .database import SessionLocal, engine, init_db

# Create database tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="CoverageX Todo API")

# Enable CORS for all origins (sufficient for this assessment/demo)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.on_event("startup")
def on_startup():
    # Ensure DB is initialized (safe no-op if already initialized)
    init_db()


@app.post("/tasks", response_model=schemas.Task)
def create_task(task_in: schemas.TaskCreate, db: Session = Depends(get_db)):
    if not task_in.title.strip():
        raise HTTPException(status_code=400, detail="Title cannot be empty")
    return crud.create_task(db, task_in)


@app.get("/tasks", response_model=List[schemas.Task])
def list_tasks(limit: int = 5, db: Session = Depends(get_db)):
    return crud.get_recent_pending_tasks(db, limit=limit)


@app.post("/tasks/{task_id}/complete", response_model=schemas.Task)
def mark_task_complete(task_id: int, db: Session = Depends(get_db)):
    task = crud.mark_task_completed(db, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task
