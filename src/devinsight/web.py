"""Server-rendered pages. Input is validated with the same schemas as the API."""
from pathlib import Path as FilePath
from typing import Annotated

from fastapi import APIRouter, Depends, Form, HTTPException, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from pydantic import ValidationError
from sqlalchemy import func, or_, select

from .auth import (MIN_PASSWORD, USERNAME, add_user, can_edit, check_password,
                   find_user, is_developer)
from .deps import IssueId, SessionDep, commit, load_user
from .ml import find_similar, suggest_category
from .models import PRIORITIES, STATUSES
from .schemas import IssueCreate, IssueUpdate
from .tables import CATEGORIES, IssueRecord

router = APIRouter(include_in_schema=False, dependencies=[Depends(load_user)])
templates = Jinja2Templates(directory=str(FilePath(__file__).parent / "templates"))

MESSAGES = {
    "created": "Issue created.",
    "updated": "Issue updated.",
    "status": "Status changed.",
    "deleted": "Issue deleted.",
    "welcome": "You are signed in.",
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


def denied(request):
    """401 for visitors, 403 for signed-in users without permission."""
    if request.state.user is None:
        return page(request, "account.html", status_code=401, mode="login",
                    errors=["Sign in first."], username="")
    return page(request, "forbidden.html", status_code=403)


def developer(request):
    user = request.state.user
    return user is not None and is_developer(user)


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


def sign_in(request, user):
    request.session.clear()
    request.session["user_id"] = user.id
    return redirect("/?msg=welcome")


@router.get("/login")
def login_form(request: Request):
    return page(request, "account.html", mode="login", errors=[], username="")


@router.post("/login")
def login(request: Request, session: SessionDep, username: Text = "", password: Text = ""):
    user = find_user(session, username)
    if user is None or not check_password(password, user.password_hash):
        return page(request, "account.html", status_code=401, mode="login",
                    errors=["Wrong username or password."], username=username)
    return sign_in(request, user)


@router.get("/register")
def register_form(request: Request):
    return page(request, "account.html", mode="register", errors=[], username="")


@router.post("/register")
def register(request: Request, session: SessionDep, username: Text = "", password: Text = ""):
    errors = []
    if not USERNAME.fullmatch(username):
        errors.append("Username: 3 to 50 letters, digits or _.")
    elif find_user(session, username):
        errors.append("This username is taken.")
    if len(password) < MIN_PASSWORD:
        errors.append(f"Password: at least {MIN_PASSWORD} characters.")
    if errors:
        return page(request, "account.html", status_code=422, mode="register",
                    errors=errors, username=username)
    return sign_in(request, add_user(session, username, password))


@router.post("/logout")
def logout(request: Request):
    request.session.clear()
    return redirect("/")


@router.get("/ui/new")
def new_form(request: Request):
    if request.state.user is None:
        return denied(request)
    return page(request, "form.html", heading="New issue", action="/ui/new",
                values={"priority": "medium"}, errors=[])


@router.post("/ui/new")
def create(request: Request, session: SessionDep, title: Text = "",
           description: Text = "", priority: Text = "medium", category: Text = "",
           confirmed: Text = ""):
    user = request.state.user
    if user is None:
        return denied(request)
    if not is_developer(user):
        priority = "medium"
    values = {"title": title, "description": description,
              "priority": priority, "category": category}
    try:
        data = IssueCreate(**{**values, "category": category or None})
    except ValidationError as error:
        return page(request, "form.html", status_code=422, heading="New issue",
                    action="/ui/new", values=values, errors=readable(error))

    if confirmed != "1":  # show suggestions before saving
        content = f"{data.title} {data.description}"
        suggested = suggest_category(content)
        values["category"] = category or suggested or ""
        similar = find_similar(content, session.scalars(select(IssueRecord)).all())
        return page(request, "form.html", heading="Review and save", action="/ui/new",
                    values=values, errors=[], review=True,
                    suggested=suggested, similar=similar)

    issue = IssueRecord(**data.model_dump(), reporter_id=user.id)
    session.add(issue)
    commit(session)
    return redirect(f"/ui/issues/{issue.id}?msg=created")


@router.get("/ui/issues/{issue_id}")
def detail(request: Request, issue_id: IssueId, session: SessionDep):
    issue = session.get(IssueRecord, issue_id)
    if issue is None:
        return not_found(request)
    return page(request, "detail.html", issue=issue,
                editable=can_edit(request.state.user, issue))


@router.get("/ui/issues/{issue_id}/edit")
def edit_form(request: Request, issue_id: IssueId, session: SessionDep):
    issue = session.get(IssueRecord, issue_id)
    if issue is None:
        return not_found(request)
    if not can_edit(request.state.user, issue):
        return denied(request)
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
    if not can_edit(request.state.user, issue):
        return denied(request)
    if not developer(request):
        priority = issue.priority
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
    if not developer(request):
        return denied(request)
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
    if not developer(request):
        return denied(request)
    session.delete(issue)
    commit(session)
    return redirect("/?msg=deleted")
