import pytest
from django.contrib.auth.models import User
from rest_framework.test import APIClient

@pytest.fixture
def api():
    return APIClient()

def test_register_success(api, db):
    response = api.post("/api/auth/register/", {
        "username": "newuser",
        "email": "new@example.com",
        "password": "Strong#Pass2026",
    })
    assert response.status_code == 201
    assert "password" not in response.data
    assert User.objects.filter(username="newuser").exists()


def test_register_password_is_hashed(api, db):
    api.post("/api/auth/register/", {
    "username": "newuser",
    "email": "new@example.com",
    "password": "Strong#Pass2026",
    })
    user = User.objects.get(username= "newuser")
    assert user.password != "Strong#Pass2026"
    assert user.check_password("Strong#Pass2026")


def test_register_weak_password_rejected(api, db):
    response = api.post("/api/auth/register/", {
        "username": "newuser",
        "password": "12345678",
    })
    assert response.status_code == 400


def test_login_wrong_password_rejected(api, db):
    new_user = User.objects.create_user(username="ali", password="Strong#Pass2026")
    response = api.post("/api/auth/login/", {
                "username": "ali",
                "password": "Strong#Pass202",
    })
    assert response.status_code == 401    


def test_token_grants_access(api, db):
    User.objects.create_user(username="ali", password="Strong#Pass2026")
    login = api.post("/api/auth/login/", {"username": "ali", "password": "Strong#Pass2026"})
    assert login.status_code == 200
    api.credentials(HTTP_AUTHORIZATION=f"Bearer {login.data['access']}")

    response = api.get("/api/products/")
    assert response.status_code == 200


