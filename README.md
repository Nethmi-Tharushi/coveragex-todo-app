# CoverageX Todo App – Full Stack Assessment Solution

This repository contains a simple full-stack **Todo Task web application** that satisfies the assessment requirements.

- **Relational DB**: PostgreSQL  
- **Backend API**: Python, FastAPI, SQLAlchemy  
- **Frontend**: SPA built with HTML, CSS, vanilla JavaScript  
- **Containerization**: All components run via Docker & `docker-compose`  

---

## Features

### User Requirements

- Create new todo tasks with **title** and **description** via the web UI.
- Only the **most recent 5 pending** todo tasks are shown in the UI.
- Mark a task as **completed** using the **“Done”** button on each task card.
- Once a task is completed, it is **no longer visible** in the UI.

### Architecture Overview

- **Database (PostgreSQL)**
  - Single table: `task`
  - Columns: `id`, `title`, `description`, `completed`, `created_at`
  - Runs inside Docker
- Includes a **Docker healthcheck** to ensure DB is fully ready before backend starts


- **Backend (FastAPI)**
  - REST endpoints:
    - `POST /tasks` – create a task
    - `GET /tasks?limit=5` – list the most recent pending tasks
    - `POST /tasks/{task_id}/complete` – mark a task as completed
  - Uses SQLAlchemy ORM for persistence.
  - Includes **unit + integration tests** (pytest + FastAPI TestClient).

- **Frontend (SPA)**
  - Simple and clean UI (desktop & mobile friendly).
  - Uses `fetch()` to talk to the backend.
  - Shows **only latest 5 pending tasks** with created timestamp and “Done” button.

---

## How to Run with Docker

> Prerequisites:
> - Docker
> - Docker Compose (or `docker compose` plugin)
> - Linux / macOS / WSL environment with Bash and basic GNU tools

### 1. Build and start all services

From the root of the project (`todo-app`):

```bash
docker compose up --build

# (or `docker-compose up --build` on older Docker versions)
```

This will start:

- **db**: PostgreSQL (internal container-only, not exposed to the host)
- **backend**: FastAPI (port `8000` on host)
- **frontend**: Nginx serving static SPA (port `8080` on host)

### 2. Open the app in your browser

Visit:

- Frontend UI: <http://localhost:8080>  
- Backend API docs (Swagger): <http://localhost:8000/docs>

---

## Manual Setup (Without Docker) – Optional

If you prefer to run it locally without Docker:

1. **Database**

   - Create a PostgreSQL database (e.g. `todo_db`) and user (e.g. `todo_user/todo_password`).
   - Adjust environment variables:
     - `POSTGRES_DB`
     - `POSTGRES_USER`
     - `POSTGRES_PASSWORD`
     - `POSTGRES_HOST` (e.g. `localhost`)
     - `POSTGRES_PORT` (e.g. `5432`)

2. **Backend**

   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # on Windows: venv\Scripts\activate
   pip install -r requirements.txt
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

3. **Frontend**

   - Simply open `frontend/index.html` in a browser **or** serve it using a simple static server.
   - Make sure the backend is reachable at `http://localhost:8000`.

---

## Running Tests

Backend tests are implemented using **pytest** and **FastAPI TestClient**.

From inside the `backend` folder:

```bash
cd backend
pytest
```

To run tests via Docker:

```bash
docker compose run --rm backend pytest
# or
docker-compose run --rm backend pytest
```

---

## Folder Structure

```text
todo-app/
├── docker-compose.yml
├── README.md
├── backend/
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── database.py
│   │   ├── models.py
│   │   ├── schemas.py
│   │   └── crud.py
│   └── tests/
│       └── test_tasks.py
└── frontend/
    ├── Dockerfile
    ├── index.html
    ├── styles.css
    └── app.js
```

---

## Notes for the Evaluator

- All three components (**DB**, **Backend**, **Frontend**) are containerized and orchestrated with `docker-compose`.
- Backend includes **unit + integration tests** for:
  - Creating tasks
  - Fetching the latest 5 pending tasks
  - Marking tasks as completed and verifying they disappear from the list
- The frontend is intentionally **simple and framework-free** (vanilla JS) to keep the stack light and focused on the assessment requirements, while still providing a modern, clean UI.
