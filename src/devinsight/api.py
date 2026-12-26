"""FastAPI application: create, read, update and delete issues."""
from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Path, Request, Response
from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from .database import Base, make_engine, make_session_factory
from .schemas import IssueCreate, IssueRead, IssueUpdate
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


def create_app(database_url=None):
    @asynccontextmanager
    async def lifespan(app):
        engine = make_engine(database_url)
        Base.metadata.create_all(engine)
        app.state.sessions = make_session_factory(engine)
        yield
        engine.dispose()

    app = FastAPI(title="DevInsight AI Lite", lifespan=lifespan)

    @app.post("/issues", response_model=IssueRead, status_code=201)
    def create_issue(data: IssueCreate, session: SessionDep):
        issue = IssueRecord(**data.model_dump())
        session.add(issue)
        commit(session)
        return issue

    @app.get("/issues", response_model=list[IssueRead])
    def list_issues(session: SessionDep):
        return session.scalars(select(IssueRecord).order_by(IssueRecord.id)).all()

    @app.get("/issues/{issue_id}", response_model=IssueRead)
    def get_issue(issue_id: IssueId, session: SessionDep):
        return find_issue(session, issue_id)

    @app.patch("/issues/{issue_id}", response_model=IssueRead)
    def update_issue(issue_id: IssueId, data: IssueUpdate, session: SessionDep):
        issue = find_issue(session, issue_id)
        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(issue, field, value)
        commit(session)
        return issue

    @app.delete("/issues/{issue_id}", status_code=204)
    def delete_issue(issue_id: IssueId, session: SessionDep):
        session.delete(find_issue(session, issue_id))
        commit(session)
        return Response(status_code=204)

    return app


app = create_app()
