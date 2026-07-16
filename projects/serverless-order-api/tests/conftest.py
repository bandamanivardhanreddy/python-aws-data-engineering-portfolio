import os
from pathlib import Path

os.environ["DATABASE_URL"] = "sqlite+pysqlite:///./test_portfolio.db"
os.environ["DYNAMODB_ENABLED"] = "false"

import pytest
from fastapi.testclient import TestClient

from app.db import Base, engine
from app.main import app


@pytest.fixture(autouse=True)
def reset_database():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)
    test_db = Path("test_portfolio.db")
    if test_db.exists():
        test_db.unlink()


@pytest.fixture
def client():
    return TestClient(app)
