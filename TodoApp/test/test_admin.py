from fastapi import status

from TodoApp.main import app

from ..database import get_db
from ..models import Todos
from ..routers.admin import get_current_user
from .utils import *

app.dependency_overrides[get_db] = override_get_db
app.dependency_overrides[get_current_user] = override_get_current_user


def test_admin_read_all_authenticated(test_todo):
    response = client.get("/admin/todo")
    print(test_todo)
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


def test_admin_delete_todo(test_todo):
    response = client.delete(f"/admin/todo/{test_todo.id}")
    assert response.status_code == status.HTTP_204_NO_CONTENT

    db = TestingSessionLocal()
    model = db.query(Todos).filter(Todos.id == 1).first()
    assert model is None


def test_admin_delete_todo_not_found(test_todo):
    response = client.delete(f"/admin/todo/234")
    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {"detail": "To do not found"}
