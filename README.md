# Task Management API

Backend API built using FastAPI and SQLite.

## Features

- Create task
- Get all tasks
- Get task by ID
- Update task
- Delete task

## Tech Stack

- FastAPI
- SQLite
- SQLAlchemy
- Pydantic

## Project Structure

```text
app/
  core/
  database/
  models/
  routes/
  schemas/
  services/
```

## Setup

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Start the API:

```bash
python -m uvicorn app.main:app --reload
```

3. Open the API docs:

```text
http://127.0.0.1:8000/docs
```

## Task Example

Create a task with JSON like this:

```json
{
  "title": "Complete Assignment",
  "description": "Build Task Management API using FastAPI",
  "status": "pending"
}
```

## API Response Example

```json
{
  "message": "Task created successfully.",
  "data": {
    "id": 1,
    "title": "Complete Assignment",
    "description": "Build Task Management API using FastAPI",
    "status": "pending",
    "created_at": "2026-05-20T10:00:00"
  }
}
```

## Short Note

### Prompts Used

I used step-by-step prompts to generate:

- project structure
- database models
- schemas
- CRUD operations
- API routes
- validation and error handling

### What Worked Well

- AI generated a clean FastAPI structure quickly
- CRUD operations were accurate
- Validation using Pydantic was easy to implement

### Issues Faced

- Initial routes had import errors
- Some validation logic was missing
- Database session handling needed correction

### How I Improved Agent Output

- Asked AI to refine code quality
- Added proper validation
- Improved folder structure
- Added error handling and response messages
