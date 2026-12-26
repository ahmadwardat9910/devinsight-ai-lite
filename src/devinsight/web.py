"""Server-rendered pages. Input is validated with the same schemas as the API."""
from pathlib import Path as FilePath
from typing import Annotated

from fastapi import APIRouter, Form, HTTPException, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from pydantic import ValidationError
from sqlalchemy import func, or_, select

from .deps import IssueId, SessionDep, commit
from .models import PRIORITIES, STATUSES
from .schemas import IssueCreate, IssueUpdate
from .tables import CATEGORIES, IssueRecord

router = APIRouter(include_in_schema=False)
templates = Jinja2Templates(directory=str(FilePath(__file__).parent / "templates"))

MESSAGES = {
    "created": "Issue created.",
    "updated": "Issue updated.",
    "status": "Status changed.",
    "deleted": "Issue deleted.",
}
OPTIONS = {"statuses": STATUSES, "priorities": PRIORITIES, "categories": CATEGORIES}
Text = Annotated[str, Form()]


def page(request, name, status_code=200, **context):
    context.update(OPTIONS)
    context["message"] = MESSAGES.get(request.query_params.get("msg"))
    return templates.TemplateResponse(request, name, context, status_code=status_code)


def redirect(url):
    return RedirectResponse(url, status_code=303)


def not_found(request):
    return page(request, "not_found.html", status_code=404)


def readable(error):
    return [
        f"{item['loc'][0] if item['loc'] else 'form'}: {item['msg']}"
        for item in error.errors()
    ]


@router.get("/")
def issue_list(request: Request, session: SessionDep, q: str = "",
               status: str = "", priority: str = "", category: str = ""):
    query = select(IssueRecord).order_by(IssueRecord.id.desc())
    keyword = q.strip().lower()
    if keyword:
        query = query.where(or_(
            func.lower(IssueRecord.title).contains(keyword, autoescape=True),
            func.lower(IssueRecord.description).contains(keyword, autoescape=True),
        ))
    if status in STATUSES:
        query = query.where(IssueRecord.status == status)
    if priority in PRIORITIES:
        query = query.where(IssueRecord.priority == priority)
    if category in CATEGORIES:
        query = query.where(IssueRecord.category == category)

    return page(
        request, "list.html",
        issues=session.scalars(query).all(),
        filters={"q": q, "status": status, "priority": priority, "category": category},
        filtered=bool(keyword or status or priority or category),
    )


@router.get("/ui/new")
def new_form(request: Request):
    return page(request, "form.html", heading="New issue", action="/ui/new",
                values={"priority": "medium"}, errors=[])


@router.post("/ui/new")
def create(request: Request, session: SessionDep, title: Text = "",
           description: Text = "", priority: Text = "medium", category: Text = ""):
    values = {"title": title, "description": description,
              "priority": priority, "category": category}
    try:
        data = IssueCreate(**{**values, "category": category or None})
    except ValidationError as error:
        return page(request, "form.html", status_code=422, heading="New issue",
                    action="/ui/new", values=values, errors=readable(error))
    issue = IssueRecord(**data.model_dump())
    session.add(issue)
    commit(session)
    return redirect(f"/ui/issues/{issue.id}?msg=created")


@router.get("/ui/issues/{issue_id}")
def detail(request: Request, issue_id: IssueId, session: SessionDep):
    issue = session.get(IssueRecord, issue_id)
    if issue is None:
        return not_found(request)
    return page(request, "detail.html", issue=issue)


@router.get("/ui/issues/{issue_id}/edit")
def edit_form(request: Request, issue_id: IssueId, session: SessionDep):
    issue = session.get(IssueRecord, issue_id)
    if issue is None:
        return not_found(request)
    values = {"title": issue.title, "description": issue.description,
              "priority": issue.priority, "category": issue.category}
    return page(request, "form.html", heading=f"Edit issue #{issue.id}",
                action=f"/ui/issues/{issue.id}/edit", values=values, errors=[])


@router.post("/ui/issues/{issue_id}/edit")
def edit(request: Request, issue_id: IssueId, session: SessionDep, title: Text = "",
         description: Text = "", priority: Text = "", category: Text = ""):
    issue = session.get(IssueRecord, issue_id)
    if issue is None:
        return not_found(request)
    values = {"title": title, "description": description,
              "priority": priority, "category": category}
    try:
        data = IssueUpdate(**{**values, "category": category or None})
    except ValidationError as error:
        return page(request, "form.html", status_code=422,
                    heading=f"Edit issue #{issue.id}",
                    action=f"/ui/issues/{issue.id}/edit",
                    values=values, errors=readable(error))
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(issue, field, value)
    commit(session)
    return redirect(f"/ui/issues/{issue.id}?msg=updated")


@router.post("/ui/issues/{issue_id}/status")
def change_status(request: Request, issue_id: IssueId, session: SessionDep, status: Text = ""):
    issue = session.get(IssueRecord, issue_id)
    if issue is None:
        return not_found(request)
    try:
        data = IssueUpdate(status=status)
    except ValidationError:
        raise HTTPException(status_code=422, detail="Invalid status") from None
    issue.status = data.status
    commit(session)
    return redirect(f"/ui/issues/{issue.id}?msg=status")


@router.post("/ui/issues/{issue_id}/delete")
def delete(request: Request, issue_id: IssueId, session: SessionDep):
    issue = session.get(IssueRecord, issue_id)
    if issue is None:
        return not_found(request)
    session.delete(issue)
    commit(session)
    return redirect("/?msg=deleted")
