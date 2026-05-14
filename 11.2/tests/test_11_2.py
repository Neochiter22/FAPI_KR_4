from pathlib import Path
import importlib.util

import pytest
from httpx import ASGITransport, AsyncClient


def load_task_app():
    module_path = Path(__file__).resolve().parents[1] / "main.py"
    spec = importlib.util.spec_from_file_location("task_11_2_main", module_path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


module = load_task_app()


@pytest.fixture(autouse=True)
def clean_state():
    module.reset_state()
    yield
    module.reset_state()


@pytest.mark.asyncio
async def test_create_user_with_faker(faker):
    user_data = {"username": faker.user_name(), "age": faker.random_int(min=18, max=70)}

    async with AsyncClient(transport=ASGITransport(app=module.app), base_url="http://test") as client:
        response = await client.post("/users", json=user_data)

    assert response.status_code == 201
    data = response.json()
    assert data["id"] == 1
    assert data["username"] == user_data["username"]
    assert data["age"] == user_data["age"]


@pytest.mark.asyncio
async def test_get_existing_user(faker):
    user_data = {"username": faker.user_name(), "age": 25}

    async with AsyncClient(transport=ASGITransport(app=module.app), base_url="http://test") as client:
        created = await client.post("/users", json=user_data)
        response = await client.get(f"/users/{created.json()['id']}")

    assert response.status_code == 200
    assert response.json()["username"] == user_data["username"]


@pytest.mark.asyncio
async def test_get_missing_user_returns_404():
    async with AsyncClient(transport=ASGITransport(app=module.app), base_url="http://test") as client:
        response = await client.get("/users/777")

    assert response.status_code == 404
    assert response.json() == {"detail": "User not found"}


@pytest.mark.asyncio
async def test_delete_existing_user(faker):
    user_data = {"username": faker.user_name(), "age": 30}

    async with AsyncClient(transport=ASGITransport(app=module.app), base_url="http://test") as client:
        created = await client.post("/users", json=user_data)
        response = await client.delete(f"/users/{created.json()['id']}")

    assert response.status_code == 204
    assert response.content == b""


@pytest.mark.asyncio
async def test_repeated_delete_returns_404(faker):
    user_data = {"username": faker.user_name(), "age": 30}

    async with AsyncClient(transport=ASGITransport(app=module.app), base_url="http://test") as client:
        created = await client.post("/users", json=user_data)
        first_delete = await client.delete(f"/users/{created.json()['id']}")
        second_delete = await client.delete(f"/users/{created.json()['id']}")

    assert first_delete.status_code == 204
    assert second_delete.status_code == 404
    assert second_delete.json() == {"detail": "User not found"}
