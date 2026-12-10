import pytest
from django.contrib.auth.models import User
from rest_framework.test import APIClient

@pytest.fixture
def api():
    return APIClient()

def test_anonymous_can_read_products(api, db):
    response = api.get("/api/products/")
    assert response.status_code == 200


def test_regular_user_cannot_create_product(api, db):
    user = User.objects.create_user(username="customer", password="Strong#Pass2026")
    api.force_authenticate(user=user)

    response = api.post("/api/products/", {"name": "Phone", "price": "100.00", "stock": 5})

    assert response.status_code == 403


def test_admin_can_create_product(api, db):
    admin = User.objects.create_user(username="boss", password="Strong#Pass2026", is_staff=True)
    api.force_authenticate(user=admin)

    response = api.post("/api/products/", {"name": "Phone", "price": "100.00", "stock": 5})

    assert response.status_code == 201