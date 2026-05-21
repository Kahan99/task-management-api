from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.schemas.task import (
    MessageResponse,
    TaskCreate,
    TaskListResponse,
    TaskRead,
    TaskResponse,
    TaskUpdate,
)
from app.services.task_service import (
    create_task as create_task_service,
    delete_task as delete_task_service,
    get_task_or_404,
    get_tasks,
    update_task as update_task_service,
)


router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.get("/", response_model=TaskListResponse)
def list_tasks(db: Session = Depends(get_db)):
    tasks = get_tasks(db)
    return {"message": "Tasks retrieved successfully.", "data": tasks}


@router.get("/{task_id}", response_model=TaskResponse)
def get_task(task_id: int, db: Session = Depends(get_db)):
    task = get_task_or_404(db, task_id)
    return {"message": "Task retrieved successfully.", "data": task}


@router.post("/", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task_route(task_in: TaskCreate, db: Session = Depends(get_db)):
    task = create_task_service(db, task_in)
    return {"message": "Task created successfully.", "data": task}


@router.put("/{task_id}", response_model=TaskResponse)
def update_task_route(task_id: int, task_in: TaskUpdate, db: Session = Depends(get_db)):
    task = update_task_service(db, task_id, task_in)
    return {"message": "Task updated successfully.", "data": task}


@router.delete("/{task_id}", response_model=MessageResponse)
def delete_task_route(task_id: int, db: Session = Depends(get_db)):
    delete_task_service(db, task_id)
    return {"message": "Task deleted successfully."}
