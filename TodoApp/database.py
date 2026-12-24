from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

SQLALCHEMY_DATABASE_URL = "sqlite:///./todosapp.db"
# SQLALCHEMY_DATABASE_URL = (
#     "postgresql://postgres:admin@localhost/TodoApplicationDatabase"
# )

# the entry point to your database - SQLite3
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# PostgreSQL
# engine = create_engine(SQLALCHEMY_DATABASE_URL)


# creates a "factory" for making Sessions. A Session is like a single conversation or
# a workspace where you do things (like adding or deleting data) before "saving" (committing) them to the database.
# individual connections - to actually read/write data.
SessionLocal = sessionmaker(autoflush=False, autocommit=False, bind=engine)

# tool that allows you to create Python classes that automatically map to database tables.
# (The blueprint for your tables)
Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
