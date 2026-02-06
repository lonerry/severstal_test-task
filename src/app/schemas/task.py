from __future__ import annotations

from datetime import datetime
from enum import Enum
from uuid import UUID

from pydantic import ConfigDict
from sqlmodel import Field, SQLModel


class TaskStatus(str, Enum):
    active = "active"
    completed = "completed"


class TaskBase(SQLModel):
    title: str = Field(min_length=1, max_length=255)
    status: TaskStatus = Field(default=TaskStatus.active)


class TaskCreate(TaskBase):
    pass


class TaskRead(TaskBase):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    created_at: datetime
    updated_at: datetime


class TaskUpdate(SQLModel):
    title: str | None = Field(default=None, min_length=1, max_length=255)
    status: TaskStatus | None = None
