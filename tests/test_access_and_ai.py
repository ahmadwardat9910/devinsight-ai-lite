from types import SimpleNamespace

from conftest import DEV
from devinsight.ml import find_similar

ISSUE = {"title": "Upload crashes", "description": "The app crashes when uploading a large file."}
REPORTER = {"username": "sara", "password": "reporter-pass"}


def test_visitor_cannot_write(visitor):
    assert visitor.post("/issues", json=ISSUE).status_code == 401
    assert visitor.post("/ui/new", data=ISSUE).status_code == 401
    assert visitor.get("/issues").json() == []


def test_wrong_password(visitor):
    response = visitor.post("/login", data={**DEV, "password": "wrong-password"})
    assert response.status_code == 401


def test_reporter_limits(visitor):
    visitor.post("/register", data=REPORTER)
    created = visitor.post("/issues", json={**ISSUE, "priority": "critical"})
    assert created.json()["priority"] == "medium"
    assert visitor.patch("/issues/1", json={"title": "New title"}).status_code == 200
    assert visitor.patch("/issues/1", json={"status": "closed"}).status_code == 403
    assert visitor.delete("/issues/1").status_code == 403
    assert visitor.post("/ui/issues/1/status", data={"status": "closed"}).status_code == 403


def test_reporter_cannot_edit_others(visitor):
    visitor.post("/login", data=DEV)
    visitor.post("/issues", json=ISSUE)
    visitor.post("/register", data=REPORTER)
    assert visitor.patch("/issues/1", json={"title": "Mine now"}).status_code == 403


def test_review_step_shows_duplicates_and_saves_nothing(client):
    client.post("/issues", json=ISSUE)
    review = client.post("/ui/new", data=ISSUE)
    assert "Review and save" in review.text
    assert "Possible duplicates" in review.text
    assert len(client.get("/issues").json()) == 1


def test_suggestions(client):
    client.post("/issues", json=ISSUE)
    result = client.post("/suggestions", json=ISSUE).json()
    assert result["category"] in {"bug", "feature", "performance", "documentation"}
    assert result["similar"][0]["id"] == 1


def test_unrelated_issue_is_not_a_duplicate():
    old = SimpleNamespace(title="Add dark theme", description="Please provide a night mode.")
    assert find_similar("Upload crashes with a large file", [old]) == []


def test_health(visitor):
    assert visitor.get("/health").json() == {"status": "ok"}
