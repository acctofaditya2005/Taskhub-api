"""
Tests for Task CRUD and ownership isolation.
"""

from fastapi.testclient import TestClient


def _register_and_login(client: TestClient, email: str) -> str:
    client.post("/auth/register", json={"email": email, "password": "secret123"})
    response = client.post("/auth/login", data={"username": email, "password": "secret123"})
    return response.json()["access_token"]


def _auth_headers(token: str) -> dict:
    return {"Authorization": f"Bearer {token}"}


def test_create_task_default_status(client: TestClient):
    token = _register_and_login(client, "task_owner1@example.com")
    response = client.post(
        "/tasks", json={"title": "Buy milk"}, headers=_auth_headers(token)
    )
    assert response.status_code == 201
    assert response.json()["status"] == "pending"


def test_list_tasks_returns_only_own_tasks(client: TestClient):
    token_a = _register_and_login(client, "task_owner2@example.com")
    token_b = _register_and_login(client, "task_owner3@example.com")

    client.post("/tasks", json={"title": "A's task"}, headers=_auth_headers(token_a))
    client.post("/tasks", json={"title": "B's task"}, headers=_auth_headers(token_b))

    response = client.get("/tasks", headers=_auth_headers(token_a))
    titles = [t["title"] for t in response.json()]
    assert titles == ["A's task"]


def test_cannot_access_others_task(client: TestClient):
    token_a = _register_and_login(client, "task_owner4@example.com")
    token_b = _register_and_login(client, "task_owner5@example.com")

    create_response = client.post(
        "/tasks", json={"title": "Private task"}, headers=_auth_headers(token_a)
    )
    task_id = create_response.json()["id"]

    response = client.get(f"/tasks/{task_id}", headers=_auth_headers(token_b))
    assert response.status_code == 404


def test_update_task(client: TestClient):
    token = _register_and_login(client, "task_owner6@example.com")
    create_response = client.post(
        "/tasks", json={"title": "Original"}, headers=_auth_headers(token)
    )
    task_id = create_response.json()["id"]

    response = client.patch(
        f"/tasks/{task_id}", json={"status": "done"}, headers=_auth_headers(token)
    )
    assert response.status_code == 200
    assert response.json()["status"] == "done"
    assert response.json()["title"] == "Original"


def test_delete_task(client: TestClient):
    token = _register_and_login(client, "task_owner7@example.com")
    create_response = client.post(
        "/tasks", json={"title": "To delete"}, headers=_auth_headers(token)
    )
    task_id = create_response.json()["id"]

    delete_response = client.delete(f"/tasks/{task_id}", headers=_auth_headers(token))
    assert delete_response.status_code == 204

    get_response = client.get(f"/tasks/{task_id}", headers=_auth_headers(token))
    assert get_response.status_code == 404


def test_unauthenticated_request_rejected(client: TestClient):
    response = client.get("/tasks")
    assert response.status_code == 401
