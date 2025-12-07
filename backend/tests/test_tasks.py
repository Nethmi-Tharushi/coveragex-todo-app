import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app, get_db
from app.database import Base

# Use an in-memory SQLite database for tests
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db

Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)

client = TestClient(app)


def test_create_task_and_list_recent():
    # Create 6 tasks
    for i in range(6):
        response = client.post(
            "/tasks",
            json={"title": f"Task {i}", "description": f"Description {i}"},
        )
        assert response.status_code == 200
        data = response.json()
        assert data["title"] == f"Task {i}"

    # Only most recent 5 should be returned
    response = client.get("/tasks")
    assert response.status_code == 200
    tasks = response.json()
    assert len(tasks) == 5
    # The most recent should be Task 5
    assert tasks[0]["title"] == "Task 5"


def test_mark_task_complete_hides_from_list():
    # Create a task
    response = client.post(
        "/tasks",
        json={"title": "Complete Me", "description": "Test desc"},
    )
    assert response.status_code == 200
    task = response.json()
    task_id = task["id"]

    # Ensure it's in the list
    response = client.get("/tasks")
    tasks = response.json()
    assert any(t["id"] == task_id for t in tasks)

    # Mark completed
    response = client.post(f"/tasks/{task_id}/complete")
    assert response.status_code == 200
    completed_task = response.json()
    assert completed_task["completed"] is True

    # It should no longer appear in list
    response = client.get("/tasks")
    tasks_after = response.json()
    assert all(t["id"] != task_id for t in tasks_after)
