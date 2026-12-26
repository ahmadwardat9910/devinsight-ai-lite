import pytest
from fastapi.testclient import TestClient

from devinsight.api import create_app

ISSUE = {"title": "Login fails", "description": "The login button does nothing."}


@pytest.fixture
def url(tmp_path):
    return f"sqlite:///{tmp_path / 'test.db'}"


@pytest.fixture
def client(url):
    with TestClient(create_app(url)) as test_client:
        yield test_client


def test_create_read_update_delete(client):
    created = client.post("/issues", json=ISSUE)
    assert created.status_code == 201
    assert created.json()["status"] == "open"
    path = f"/issues/{created.json()['id']}"

    assert client.get(path).json()["title"] == "Login fails"
    assert len(client.get("/issues").json()) == 1

    updated = client.patch(path, json={"status": "resolved"})
    assert updated.status_code == 200
    assert client.get(path).json()["status"] == "resolved"

    assert client.delete(path).status_code == 204
    assert client.get(path).status_code == 404


@pytest.mark.parametrize("body", [
    {},
    {**ISSUE, "title": "  "},
    {**ISSUE, "priority": "urgent"},
    {**ISSUE, "id": 99},
])
def test_invalid_create_saves_nothing(client, body):
    assert client.post("/issues", json=body).status_code == 422
    assert client.get("/issues").json() == []


@pytest.mark.parametrize("body", [{}, {"title": None}, {"status": "done"}])
def test_invalid_update(client, body):
    client.post("/issues", json=ISSUE)
    assert client.patch("/issues/1", json=body).status_code == 422


def test_unknown_id(client):
    assert client.get("/issues/999").status_code == 404
    assert client.patch("/issues/999", json={"status": "closed"}).status_code == 404
    assert client.delete("/issues/999").status_code == 404


def test_data_survives_restart(url):
    with TestClient(create_app(url)) as first:
        first.post("/issues", json=ISSUE)
    with TestClient(create_app(url)) as second:
        assert second.get("/issues/1").json()["title"] == "Login fails"
