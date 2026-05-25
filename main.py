from fastapi import FastAPI, Request, Form, Depends, status
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from sqlmodel import Session, select
from typing import Optional

from database import create_db_and_tables, get_session
from models import User, ReviewSession
from utils import password_context, get_current_user
from ai_service import analyze_issue



app = FastAPI()
templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")




@app.on_event("startup")
def on_startup():
    create_db_and_tables()



# ─── AUTH ────────────────────────────────────────────

@app.get("/register", response_class=HTMLResponse)
def register(request: Request):
    return templates.TemplateResponse(request=request, name="register.html")

@app.post("/register")
def handle_register(
    username: str = Form(),
    email: str = Form(),
    password: str = Form(),
    db: Session = Depends(get_session)
):
    hashed = password_context.hash(password)
    new_user = User(username=username, email=email, hashed_password=hashed)
    db.add(new_user)
    db.commit()
    return RedirectResponse(url="/login", status_code=status.HTTP_303_SEE_OTHER)


@app.get("/login", response_class=HTMLResponse)
def login(request: Request):
    return templates.TemplateResponse(request=request, name="login.html")

@app.post("/login")
def handle_login(
    username: str = Form(),
    password: str = Form(),
    db: Session = Depends(get_session)
):
    user = db.exec(select(User).where(User.username == username)).first()

    if not user or not password_context.verify(password, user.hashed_password):
        return RedirectResponse(url="/login", status_code=status.HTTP_303_SEE_OTHER)

    response = RedirectResponse(url="/", status_code=status.HTTP_303_SEE_OTHER)
    response.set_cookie(key="session_id", value=str(user.id))
    return response

@app.get("/logout")
def handle_logout():
    response = RedirectResponse(url="/login", status_code=status.HTTP_303_SEE_OTHER)
    response.delete_cookie(key="session_id")
    return response

# ─── DASHBOARD ───────────────────────────────────────

@app.get("/", response_class=HTMLResponse)
def index(
    request: Request,
    db: Session = Depends(get_session),
    user: Optional[User] = Depends(get_current_user)
):
    if not user:
        return RedirectResponse(url="/login", status_code=status.HTTP_303_SEE_OTHER)

    sessions = db.exec(select(ReviewSession).where(ReviewSession.user_id == user.id)).all()

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"user": user, "sessions": sessions}
    )

# ─── SUBMIT ──────────────────────────────────────────

@app.post("/submit")
def handle_submit(
    language: str = Form(),
    issue_description: str = Form(),
    db: Session = Depends(get_session),
    user: Optional[User] = Depends(get_current_user)
):
    if not user:
        return RedirectResponse(url="/login", status_code=status.HTTP_303_SEE_OTHER)

    new_session = ReviewSession(
        user_id=user.id,
        language=language,
        issue_description=issue_description,
        ai_status="PENDING"
    )
    db.add(new_session)
    db.commit()
    db.refresh(new_session)

    try:
        result = analyze_issue(language, issue_description)
        new_session.ai_category = result["ai_category"]
        new_session.ai_difficulty = result["ai_difficulty"]
        new_session.ai_recommendation = result["ai_recommendation"]
        new_session.ai_status = "SUCCESS"
    except Exception as e:
        new_session.ai_status = "FAILED"
        new_session.error_message = str(e)

    db.commit()
    return RedirectResponse(url="/", status_code=status.HTTP_303_SEE_OTHER)