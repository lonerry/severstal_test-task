from __future__ import annotations

from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from app.models.task import Task
from app.repositories.task_repository import TaskRepository
from app.schemas.task import TaskCreate, TaskStatus, TaskUpdate


class TaskService:
    def __init__(self, session: AsyncSession) -> None:
        self._repo = TaskRepository(session)

    async def create_task(self, data: TaskCreate) -> Task:
        return await self._repo.create(data)

    async def get_task(self, task_id: UUID) -> Task | None:
        return await self._repo.get(task_id)

    async def list_tasks(
        self, *, offset: int = 0, limit: int = 100, status: TaskStatus | None = None
    ) -> list[Task]:
        return await self._repo.list(offset=offset, limit=limit, status=status)

    async def update_task(self, task: Task, patch: TaskUpdate) -> Task:
        return await self._repo.update(task, patch)

    async def delete_task(self, task: Task) -> None:
        await self._repo.delete(task)
