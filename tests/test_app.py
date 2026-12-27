
import os

# Configure a test-only secret before importing the application.
os.environ.setdefault(
    "FLASK_SECRET_KEY",
    "test-secret-key-only"
)

import pytest

from app import app
from werkzeug.security import generate_password_hash, check_password_hash


@pytest.fixture
def client():
    app.config["TESTING"] = True
    app.config["SECRET_KEY"] = "test-secret-key-only"

    with app.test_client() as client:
        yield client


def test_homepage_loads(client):
    response = client.get("/")
    assert response.status_code == 200


def test_login_page_loads(client):
    response = client.get("/login")
    assert response.status_code == 200


def test_register_page_loads(client):
    response = client.get("/register")
    assert response.status_code == 200


def test_dashboard_requires_login(client):
    response = client.get("/dashboard")
    assert response.status_code == 302
    assert "/login" in response.location


def test_dashboard_loads_after_login(client):
    with client.session_transaction() as session:
        session["user_id"] = 1
        session["user_name"] = "Test User"

    response = client.get("/dashboard")
    assert response.status_code == 200


def test_registration_rejects_missing_fields(client):
    response = client.post(
        "/register",
        data={
            "name": "",
            "email": "",
            "password": ""
        }
    )

    assert response.status_code == 200
    assert b"Please complete all fields." in response.data


def test_password_hashing():
    password = "TestPassword123"
    hashed_password = generate_password_hash(password)

    assert hashed_password != password
    assert check_password_hash(hashed_password, password)
    assert not check_password_hash(hashed_password, "WrongPassword")

