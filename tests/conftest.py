import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.db import engine, get_session
from app.main import app
from app.models import User


@pytest.fixture
def session():
    """A database session whose changes are all undone after each test."""
    with engine.connect() as connection:
        transaction = connection.begin()
        with Session(
            bind=connection, join_transaction_mode="create_savepoint"
        ) as test_session:
            test_session.add(
                User(email="test.user@example.com", name="Test User", role="employee")
            )
            test_session.commit()
            yield test_session
        transaction.rollback()


@pytest.fixture
def client(session):
    app.dependency_overrides[get_session] = lambda: session
    yield TestClient(app)
    app.dependency_overrides.clear()
