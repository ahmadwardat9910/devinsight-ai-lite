"""Helpers shared by the API and the web pages."""
from typing import Annotated

from fastapi import Depends, HTTPException, Path, Request
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from .tables import IssueRecord


def get_session(request: Request):
    with request.app.state.sessions() as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]
IssueId = Annotated[int, Path(ge=1, le=2_147_483_647)]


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
