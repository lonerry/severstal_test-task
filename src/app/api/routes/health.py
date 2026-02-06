from __future__ import annotations

from fastapi import APIRouter
from sqlalchemy import text

from app.db.session import async_session_factory

router = APIRouter()


@router.get("/health")
async def health() -> dict[str, str]:
    try:
        async with async_session_factory() as session:
            await session.execute(text("SELECT 1"))
    except Exception:
        return {"status": "degraded", "db": "unavailable"}
    else:
        return {"status": "ok", "db": "ok"}
