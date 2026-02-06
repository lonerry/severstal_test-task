from __future__ import annotations

from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, Response, status

from app.api.deps import get_task_service
from app.schemas.task import TaskCreate, TaskRead, TaskStatus, TaskUpdate
from app.services.task_service import TaskService

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.post("", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
async def create_task(
    payload: TaskCreate, service: TaskService = Depends(get_task_service)
) -> TaskRead:
    task = await service.create_task(payload)
    return TaskRead.model_validate(task)


@router.get("", response_model=list[TaskRead])
async def list_tasks(
    service: TaskService = Depends(get_task_service),
    offset: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    status_filter: TaskStatus | None = Query(None, alias="status"),
) -> list[TaskRead]:
    items = await service.list_tasks(offset=offset, limit=limit, status=status_filter)
    return [TaskRead.model_validate(t) for t in items]


@router.get("/{task_id}", response_model=TaskRead)
async def get_task(task_id: UUID, service: TaskService = Depends(get_task_service)) -> TaskRead:
    task = await service.get_task(task_id)
    if task is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    return TaskRead.model_validate(task)


@router.patch("/{task_id}", response_model=TaskRead)
async def update_task(
    task_id: UUID, patch: TaskUpdate, service: TaskService = Depends(get_task_service)
) -> TaskRead:
    task = await service.get_task(task_id)
    if task is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    updated = await service.update_task(task, patch)
    return TaskRead.model_validate(updated)


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT, response_class=Response)
async def delete_task(task_id: UUID, service: TaskService = Depends(get_task_service)) -> Response:
    task = await service.get_task(task_id)
    if task is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    await service.delete_task(task)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
