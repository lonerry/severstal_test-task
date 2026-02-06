from uuid import UUID

import pytest


@pytest.mark.anyio("asyncio")
async def test_health(client):
    resp = await client.get("/health")
    assert resp.status_code == 200
    assert resp.json()["status"] == "ok"


@pytest.mark.anyio("asyncio")
async def test_create_and_get_task(client):
    create = await client.post("/api/v1/tasks", json={"title": "Buy milk", "status": "active"})
    assert create.status_code == 201
    created = create.json()
    UUID(created["id"])
    assert created["title"] == "Buy milk"
    assert created["status"] == "active"

    get_one = await client.get(f"/api/v1/tasks/{created['id']}")
    assert get_one.status_code == 200
    assert get_one.json()["id"] == created["id"]


@pytest.mark.anyio("asyncio")
async def test_list_tasks(client):
    await client.post("/api/v1/tasks", json={"title": "T1"})
    await client.post("/api/v1/tasks", json={"title": "T2", "status": "completed"})

    resp = await client.get("/api/v1/tasks?limit=10&offset=0")
    assert resp.status_code == 200
    items = resp.json()
    assert len(items) >= 2

    only_completed = await client.get("/api/v1/tasks?status=completed")
    assert only_completed.status_code == 200
    assert all(t["status"] == "completed" for t in only_completed.json())
