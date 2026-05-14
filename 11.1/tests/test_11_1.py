from pathlib import Path
import importlib.util

from fastapi.testclient import TestClient


def load_task_app():
    module_path = Path(__file__).resolve().parents[1] / "main.py"
    spec = importlib.util.spec_from_file_location("task_11_1_main", module_path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


module = load_task_app()
client = TestClient(module.app)


def setup_function():
    module.reset_state()


def test_create_user():
    response = client.post("/users", json={"username": "nikita", "age": 20})

    assert response.status_code == 201
    assert response.json() == {"id": 1, "username": "nikita", "age": 20}


def test_get_existing_user():
    created = client.post("/users", json={"username": "user1", "age": 22}).json()

    response = client.get(f"/users/{created['id']}")

    assert response.status_code == 200
    assert response.json()["username"] == "user1"
    assert response.json()["age"] == 22


def test_get_missing_user_returns_404():
    response = client.get("/users/999")

    assert response.status_code == 404
    assert response.json() == {"detail": "User not found"}


def test_delete_existing_user():
    created = client.post("/users", json={"username": "delete_me", "age": 21}).json()

    response = client.delete(f"/users/{created['id']}")

    assert response.status_code == 204
    assert response.content == b""


def test_delete_missing_user_returns_404():
    response = client.delete("/users/999")

    assert response.status_code == 404
    assert response.json() == {"detail": "User not found"}
