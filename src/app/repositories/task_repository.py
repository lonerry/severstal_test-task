from __future__ import annotations

from datetime import UTC, datetime
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession
from sqlmodel import col, select

from app.models.task import Task
from app.schemas.task import TaskCreate, TaskStatus, TaskUpdate


class TaskRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def create(self, data: TaskCreate) -> Task:
        task = Task.model_validate(data)
        self._session.add(task)
        await self._session.commit()
        await self._session.refresh(task)
        return task

    async def get(self, task_id: UUID) -> Task | None:
        return await self._session.get(Task, task_id)

    async def list(
        self, *, offset: int = 0, limit: int = 100, status: TaskStatus | None = None
    ) -> list[Task]:
        limit = max(1, min(limit, 500))
        offset = max(0, offset)

        stmt = select(Task).order_by(col(Task.created_at).desc()).offset(offset).limit(limit)
        if status is not None:
            stmt = stmt.where(Task.status == status)
        res = await self._session.execute(stmt)
        return list(res.scalars().all())

    async def update(self, task: Task, patch: TaskUpdate) -> Task:
        has_changes = False
        if patch.title is not None and patch.title != task.title:
            task.title = patch.title
            has_changes = True
        if patch.status is not None and patch.status != task.status:
            task.status = patch.status
            has_changes = True

        if has_changes:
            task.updated_at = datetime.now(UTC)
            self._session.add(task)
            await self._session.commit()
            await self._session.refresh(task)
        return task

    async def delete(self, task: Task) -> None:
        await self._session.delete(task)
        await self._session.commit()
