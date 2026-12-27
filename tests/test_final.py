from conftest import DEV
from devinsight.auth import check_password, hash_password

ISSUE = {"title": "Slow search", "description": "Searching takes a very long time."}


def test_passwords_are_salted_and_hashed():
    first, second = hash_password("secret-pass-1"), hash_password("secret-pass-1")
    assert "secret-pass-1" not in first
    assert first != second
    assert check_password("secret-pass-1", first)
    assert not check_password("other-pass", first)


def test_sign_out_removes_access(client):
    client.post("/logout")
    assert client.post("/issues", json=ISSUE).status_code == 401


def test_category_filter(client):
    client.post("/issues", json={**ISSUE, "category": "performance"})
    assert "Slow search" in client.get("/?category=performance").text
    assert "No issues match" in client.get("/?category=bug").text
