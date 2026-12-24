from fastapi import status

from TodoApp.main import app

from ..database import get_db
from ..models import Todos
from ..routers.todos import get_current_user
from .utils import *

app.dependency_overrides[get_db] = override_get_db
app.dependency_overrides[get_current_user] = override_get_current_user


def test_read_all_authenticated(test_todo):
    response = client.get("/todos")
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == [
        {
            "title": test_todo.title,
            "description": test_todo.description,
            "priority": test_todo.priority,
            "complete": test_todo.complete,
            "owner_id": test_todo.owner_id,
            "id": test_todo.id,
        }
    ]


def test_read_one_authenticated(test_todo):
    response = client.get(f"/todos/todo/{test_todo.id}")
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {
        "title": test_todo.title,
        "description": test_todo.description,
        "priority": test_todo.priority,
        "complete": test_todo.complete,
        "owner_id": test_todo.owner_id,
        "id": test_todo.id,
    }


def test_read_one_authenticated_not_found():
    response = client.get("/todos/todo/999")
    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {"detail": "To-do not found"}


def test_create_todo(test_todo):
    request_data = {
        "title": "Test to do",
        "description": "New test to do",
        "priority": 5,
        "complete": False,
    }
    response = client.post("/todos/todo/", json=request_data)
    assert response.status_code == status.HTTP_201_CREATED

    db = TestingSessionLocal()
    model = db.query(Todos).filter(Todos.id == 2).first()
    assert model.title == request_data["title"]
    assert model.description == request_data["description"]
    assert model.priority == request_data["priority"]
    assert model.complete == request_data["complete"]


def test_update_todo(test_todo):
    request_data = {
        "title": "Change title",
        "description": "Change title of the to do",
        "priority": 5,
        "complete": False,
    }
    response = client.put(f"/todos/todo/{test_todo.id}", json=request_data)
    assert response.status_code == status.HTTP_204_NO_CONTENT

    db = TestingSessionLocal()
    model = db.query(Todos).filter(Todos.id == 1).first()
    assert model.title == request_data["title"]


def test_update_todo_not_found(test_todo):
    request_data = {
        "title": "Change title",
        "description": "Change title of the to do",
        "priority": 5,
        "complete": False,
    }
    response = client.put(f"/todos/todo/999", json=request_data)
    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {"detail": "To-do not found"}


def test_delete_todo(test_todo):
    response = client.delete(f"/todos/todo/{test_todo.id}")
    assert response.status_code == status.HTTP_204_NO_CONTENT

    db = TestingSessionLocal()
    model = db.query(Todos).filter(Todos.id == 1).first()
    assert model is None


def test_delete_todo_not_found(test_todo):
    response = client.delete(f"/todos/todo/232")
    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {"detail": "To-do not found"}
