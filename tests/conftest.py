import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from fastapi.testclient import TestClient  # noqa: E402

from devinsight.api import create_app  # noqa: E402

DEV = {"username": "dev_user", "password": "test-password-1"}


@pytest.fixture(autouse=True)
def developer_account(monkeypatch):
    monkeypatch.setenv("DEV_USERNAME", DEV["username"])
    monkeypatch.setenv("DEV_PASSWORD", DEV["password"])


@pytest.fixture
def url(tmp_path):
    return f"sqlite:///{tmp_path / 'test.db'}"


@pytest.fixture
def visitor(url):
    with TestClient(create_app(url)) as client:
        yield client


@pytest.fixture
def client(visitor):
    """A client signed in as the developer."""
    visitor.post("/login", data=DEV)
    return visitor
