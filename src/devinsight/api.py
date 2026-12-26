"""FastAPI application: JSON API and web pages."""
from contextlib import asynccontextmanager

from fastapi import FastAPI, Response
from sqlalchemy import select

from .database import Base, make_engine, make_session_factory
from .deps import IssueId, SessionDep, commit, find_issue
from .schemas import IssueCreate, IssueRead, IssueUpdate
from .tables import IssueRecord
from .web import router as web_router


def create_app(database_url=None):
    @asynccontextmanager
    async def lifespan(app):
        engine = make_engine(database_url)
        Base.metadata.create_all(engine)
        app.state.sessions = make_session_factory(engine)
        yield
        engine.dispose()

    app = FastAPI(title="DevInsight AI Lite", lifespan=lifespan)
    app.include_router(web_router)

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
