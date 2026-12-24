from fastapi import status

from TodoApp.main import app

from ..database import get_db
from ..routers.todos import get_current_user
from .utils import *

app.dependency_overrides[get_db] = override_get_db
app.dependency_overrides[get_current_user] = override_get_current_user


def test_return_user(test_user):
    response = client.get("/users")
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["username"] == test_user.username
    assert response.json()["email"] == test_user.email
    assert response.json()["first_name"] == test_user.first_name
    assert response.json()["last_name"] == test_user.last_name
    assert response.json()["phone_number"] == test_user.phone_number
    assert response.json()["role"] == test_user.role


def test_change_password_success(test_user):
    response = client.put(
        "/users/change_password",
        json={"password": "test_password", "new_password": "NEW_PASSW0RD"},
    )
    assert response.status_code == status.HTTP_204_NO_CONTENT


def test_change_password_invalid(test_user):
    response = client.put(
        "/users/change_password",
        json={"password": "wrongPassword", "new_password": "NEW_PASSW0RD"},
    )
    assert response.status_code == status.HTTP_401_UNAUTHORIZED
    assert response.json() == {"detail": "Error on password change"}


def test_change_phone_number_success(test_user):
    response = client.put("/users/phone_number/111-33-444")
    assert response.status_code == status.HTTP_204_NO_CONTENT
