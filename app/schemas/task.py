from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


TaskStatus = Literal["pending", "in_progress", "completed"]


class TaskBase(BaseModel):
    description: str | None = None
    status: TaskStatus = "pending"


class TaskCreate(TaskBase):
    title: str = Field(..., min_length=1)


class TaskUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    status: TaskStatus | None = None


class TaskRead(TaskBase):
    id: int
    title: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class TaskResponse(BaseModel):
    message: str
    data: TaskRead


class TaskListResponse(BaseModel):
    message: str
    data: list[TaskRead]


class MessageResponse(BaseModel):
    message: str
