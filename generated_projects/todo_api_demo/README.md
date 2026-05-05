# todo_api_demo

A generated FastAPI Todo API produced by AI Dev Agent.

## Features

- Health check endpoint
- Create todos
- List todos
- Read a todo by id
- Update title, description, or completion state
- Mark a todo as complete
- Delete todos
- Pytest coverage for the core API flow

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest
uvicorn app.main:app --reload
```

On Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest
uvicorn app.main:app --reload
```

## Try the API

Open the interactive API docs:

```text
http://127.0.0.1:8000/docs
```

Create a todo:

```bash
curl -X POST http://127.0.0.1:8000/todos \
  -H "Content-Type: application/json" \
  -d '{"title":"Ship demo", "description":"Run tests and push to GitHub"}'
```

## Notes

This demo intentionally uses in-memory storage so reviewers can run it without setting up a database. Replace `TodoStore` with a database-backed repository when moving to production.
