# Re usable code
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import StaticPool, create_engine, text
from sqlalchemy.orm import sessionmaker

from TodoApp.main import app

from ..database import Base
from ..models import Todos, Users
from ..routers.auth import bcrypt_context

SQLALCHEMY_DATABASE_URL = "sqlite:///./testdb.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)


TestingSessionLocal = sessionmaker(autoflush=False, autocommit=False, bind=engine)

Base.metadata.create_all(bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


def override_get_current_user():
    return {"username": "RC", "id": 1, "role": "admin"}


client = TestClient(app)


# Fixtures - By default, this fixture runs once for each
# test function that requests it.
@pytest.fixture
def test_todo():
    todo = Todos(
        title="Learn to code",
        description="Learn it quick",
        priority=5,
        complete=False,
        owner_id=1,
    )

    db = TestingSessionLocal()
    db.add(todo)
    # Flushes pending changes and saves the transaction to the database.
    db.commit()

    # Pause the fixture and provide the Todo to the test
    yield todo

    # Clean up the database, 'with' - automatic closes connection
    with engine.begin() as connection:
        connection.execute(text("DELETE from todos;"))
    # connection.commit() - used only for engine.connect() manual commit


@pytest.fixture
def test_user():
    user = Users(
        username="rahul",
        email="rc@gmail.com",
        first_name="rahul",
        last_name="chidu",
        hashed_password=bcrypt_context.hash("test_password"),
        role="admin",
        phone_number="11-222-333",
    )

    db = TestingSessionLocal()
    db.add(user)
    db.commit()
    yield user

    with engine.begin() as connection:
        connection.execute(text("DELETE from users;"))
