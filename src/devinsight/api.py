"""FastAPI application: JSON API and web pages."""
import os
import secrets
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Response
from sqlalchemy import select, text
from starlette.middleware.sessions import SessionMiddleware

from .auth import can_edit, ensure_developer, is_developer
from .database import Base, make_engine, make_session_factory
from .deps import IssueId, SessionDep, UserDep, commit, find_issue
from .ml import find_similar, suggest_category
from .schemas import IssueCreate, IssueRead, IssueUpdate
from .tables import IssueRecord
from .web import router as web_router


def create_app(database_url=None):
    @asynccontextmanager
    async def lifespan(app):
        engine = make_engine(database_url)
        Base.metadata.create_all(engine)
        app.state.sessions = make_session_factory(engine)
        with app.state.sessions() as session:
            ensure_developer(session)
        yield
        engine.dispose()

    app = FastAPI(title="DevInsight AI Lite", lifespan=lifespan)
    app.add_middleware(
        SessionMiddleware,
        secret_key=os.getenv("SECRET_KEY") or secrets.token_hex(32),
        same_site="lax",
        https_only=os.getenv("COOKIE_SECURE") == "1",
    )
    app.include_router(web_router)

    @app.get("/health")
    def health(session: SessionDep):
        session.execute(text("SELECT 1"))
        return {"status": "ok"}

    @app.post("/suggestions")
    def suggestions(data: IssueCreate, user: UserDep, session: SessionDep):
        content = f"{data.title} {data.description}"
        similar = find_similar(content, session.scalars(select(IssueRecord)).all())
        return {
            "category": suggest_category(content),
            "similar": [{"id": i.id, "title": i.title, "score": s} for i, s in similar],
        }

    @app.post("/issues", response_model=IssueRead, status_code=201)
    def create_issue(data: IssueCreate, user: UserDep, session: SessionDep):
        issue = IssueRecord(**data.model_dump(), reporter_id=user.id)
        if not is_developer(user):
            issue.priority = "medium"  # only developers set priority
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
    def update_issue(issue_id: IssueId, data: IssueUpdate, user: UserDep, session: SessionDep):
        issue = find_issue(session, issue_id)
        changes = data.model_dump(exclude_unset=True)
        restricted = {"status", "priority"} & changes.keys()
        if not can_edit(user, issue) or (restricted and not is_developer(user)):
            raise HTTPException(status_code=403, detail="Not allowed")
        for field, value in changes.items():
            setattr(issue, field, value)
        commit(session)
        return issue

    @app.delete("/issues/{issue_id}", status_code=204)
    def delete_issue(issue_id: IssueId, user: UserDep, session: SessionDep):
        issue = find_issue(session, issue_id)
        if not is_developer(user):
            raise HTTPException(status_code=403, detail="Not allowed")
        session.delete(issue)
        commit(session)
        return Response(status_code=204)

    return app


app = create_app()
