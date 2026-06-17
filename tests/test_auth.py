"""
Tests for registration and login.
"""

from fastapi.testclient import TestClient


def test_register_creates_user(client: TestClient):
    response = client.post(
        "/auth/register", json={"email": "alice@example.com", "password": "secret123"}
    )
    assert response.status_code == 201
    body = response.json()
    assert body["email"] == "alice@example.com"
    assert "id" in body
    assert "password" not in body


def test_register_duplicate_email_rejected(client: TestClient):
    client.post("/auth/register", json={"email": "bob@example.com", "password": "secret123"})
    response = client.post(
        "/auth/register", json={"email": "bob@example.com", "password": "different"}
    )
    assert response.status_code == 400


def test_login_success_returns_token(client: TestClient):
    client.post("/auth/register", json={"email": "carol@example.com", "password": "secret123"})
    response = client.post(
        "/auth/login", data={"username": "carol@example.com", "password": "secret123"}
    )
    assert response.status_code == 200
    body = response.json()
    assert "access_token" in body
    assert body["token_type"] == "bearer"


def test_login_wrong_password_rejected(client: TestClient):
    client.post("/auth/register", json={"email": "dave@example.com", "password": "secret123"})
    response = client.post(
        "/auth/login", data={"username": "dave@example.com", "password": "wrongpassword"}
    )
    assert response.status_code == 401


def test_login_nonexistent_user_rejected(client: TestClient):
    response = client.post(
        "/auth/login", data={"username": "ghost@example.com", "password": "whatever"}
    )
    assert response.status_code == 401
