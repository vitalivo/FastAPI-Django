import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_register_user():
    response = client.post("/auth/register", json={
        "email": "newuser@example.com",
        "password": "securepass"
    })
    assert response.status_code == 200 or response.status_code == 400
    assert "detail" in response.json() or "access_token" in response.json()

def test_login_json_success():
    response = client.post("/auth/login-json", json={
        "email": "user@example.com",
        "password": "string"
    })
    assert response.status_code == 200
    assert "access_token" in response.json()

def test_login_form_success():
    response = client.post("/auth/login-form", data={
        "username": "user@example.com",
        "password": "string"
    })
    assert response.status_code == 200
    assert "access_token" in response.json()

def test_login_wrong_password():
    response = client.post("/auth/login-json", json={
        "email": "user@example.com",
        "password": "wrongpass"
    })
    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid credentials"