"""Helpers shared by the API and the web pages."""
from typing import Annotated

from fastapi import Depends, HTTPException, Path, Request
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from .tables import IssueRecord, User


def get_session(request: Request):
    with request.app.state.sessions() as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]
IssueId = Annotated[int, Path(ge=1, le=2_147_483_647)]


def load_user(request: Request, session: SessionDep):
    user_id = request.session.get("user_id")
    user = session.get(User, user_id) if user_id else None
    request.state.user = user
    return user


def require_user(user: Annotated[User | None, Depends(load_user)]):
    if user is None:
        raise HTTPException(status_code=401, detail="Sign in first")
    return user


UserDep = Annotated[User, Depends(require_user)]


def find_issue(session, issue_id):
    issue = session.get(IssueRecord, issue_id)
    if issue is None:
        raise HTTPException(status_code=404, detail="Issue not found")
    return issue


def commit(session):
    try:
        session.commit()
    except SQLAlchemyError:
        session.rollback()
        # Database details are not returned to the client
        raise HTTPException(status_code=500, detail="Could not save the change") from None
