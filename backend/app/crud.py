from typing import List, Optional
from sqlalchemy.orm import Session

from . import models, schemas


def create_task(db: Session, task_in: schemas.TaskCreate) -> models.Task:
    db_task = models.Task(
        title=task_in.title.strip(),
        description=(task_in.description or "").strip() or None,
    )
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task


def get_recent_pending_tasks(db: Session, limit: int = 5) -> List[models.Task]:
    return (
        db.query(models.Task)
        .filter(models.Task.completed == False)  # noqa: E712
        .order_by(models.Task.created_at.desc(), models.Task.id.desc())
        .limit(limit)
        .all()
    )


def mark_task_completed(db: Session, task_id: int) -> Optional[models.Task]:
    task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if not task:
        return None
    task.completed = True
    db.commit()
    db.refresh(task)
    return task
