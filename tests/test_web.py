import pytest
from fastapi.testclient import TestClient

from devinsight.api import create_app

FORM = {"title": "Login fails", "description": "The login button does nothing.",
        "priority": "high", "category": "bug"}


@pytest.fixture
def client(tmp_path):
    with TestClient(create_app(f"sqlite:///{tmp_path / 'web.db'}")) as test_client:
        yield test_client


def test_create_edit_and_change_status(client):
    assert "No issues yet" in client.get("/").text
    assert "Issue created." in client.post("/ui/new", data=FORM).text

    edited = client.post("/ui/issues/1/edit", data={**FORM, "title": "Login is broken"})
    assert "Issue updated." in edited.text

    changed = client.post("/ui/issues/1/status", data={"status": "resolved"})
    assert "Status changed." in changed.text
    assert client.get("/issues/1").json()["status"] == "resolved"
    assert client.get("/issues/1").json()["title"] == "Login is broken"


def test_invalid_form_saves_nothing(client):
    response = client.post("/ui/new", data={**FORM, "title": "   "})
    assert response.status_code == 422
    assert "Please fix the following" in response.text
    assert client.get("/issues").json() == []


def test_search_and_filter(client):
    client.post("/ui/new", data=FORM)
    assert "Login fails" in client.get("/?q=login&priority=high").text
    assert "No issues match" in client.get("/?q=printer").text
    assert "No issues match" in client.get("/?status=closed").text
    assert "No issues match" in client.get("/?q=%25").text


def test_html_in_input_is_escaped(client):
    client.post("/ui/new", data={**FORM, "title": "<script>x</script>"})
    assert "<script>x</script>" not in client.get("/").text


def test_delete_and_missing_issue(client):
    client.post("/ui/new", data=FORM)
    assert "Issue deleted." in client.post("/ui/issues/1/delete").text
    assert client.get("/ui/issues/1").status_code == 404
