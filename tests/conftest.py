import os

os.environ.setdefault("DATABASE_URL", "sqlite+aiosqlite:///:memory:")

import pytest
from httpx import ASGITransport, AsyncClient

from app.db.init import create_db_and_tables
from app.main import app


@pytest.fixture(autouse=True, scope="module")
async def _prepare_db() -> None:
    await create_db_and_tables()
    yield


@pytest.fixture()
async def client():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as c:
        yield c
