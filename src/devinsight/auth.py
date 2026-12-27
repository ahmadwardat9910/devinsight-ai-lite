"""Password hashing, accounts and permission rules."""
import hashlib
import hmac
import os
import re

from sqlalchemy import select

from .tables import User

ITERATIONS = 200_000
USERNAME = re.compile(r"[A-Za-z0-9_]{3,50}")
MIN_PASSWORD = 8


def hash_password(password):
    salt = os.urandom(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, ITERATIONS)
    return f"{salt.hex()}${digest.hex()}"


def check_password(password, stored):
    salt, digest = stored.split("$")
    attempt = hashlib.pbkdf2_hmac("sha256", password.encode(), bytes.fromhex(salt), ITERATIONS)
    return hmac.compare_digest(attempt.hex(), digest)


def find_user(session, username):
    return session.scalar(select(User).where(User.username == username))


def add_user(session, username, password, role="reporter"):
    user = User(username=username, password_hash=hash_password(password), role=role)
    session.add(user)
    session.commit()
    return user


def ensure_developer(session):
    """Create the developer account from environment variables, if set."""
    username = os.getenv("DEV_USERNAME", "")
    password = os.getenv("DEV_PASSWORD", "")
    if USERNAME.fullmatch(username) and len(password) >= MIN_PASSWORD:
        if find_user(session, username) is None:
            add_user(session, username, password, role="developer")


def is_developer(user):
    return user.role == "developer"


def can_edit(user, issue):
    if user is None:
        return False
    return is_developer(user) or (issue.reporter_id == user.id and issue.status == "open")
