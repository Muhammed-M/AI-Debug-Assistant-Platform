from fastapi import Request, Depends
from sqlmodel import Session, select
from passlib.context import CryptContext
from database import get_session
from models import User

password_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_current_user(request: Request, db: Session = Depends(get_session)):
    user_id = request.cookies.get("session_id")
    if not user_id:
        return None
    user = db.get(User, int(user_id))
    return user