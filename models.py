from typing import Optional, List
from sqlmodel import SQLModel, Field, Relationship

class User(SQLModel, table=True):
    __tablename__ = "users"
    id: Optional[int] = Field(default=None, primary_key=True)
    username: str = Field(unique=True, nullable=False)
    email: str = Field(unique=True, nullable=False)
    hashed_password: str = Field(nullable=False)
    sessions: List["ReviewSession"] = Relationship(back_populates="owner")

class ReviewSession(SQLModel, table=True):
    __tablename__ = "review_sessions"
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="users.id")
    language: str
    issue_description: str
    ai_category: Optional[str] = None
    ai_difficulty: Optional[str] = None
    ai_recommendation: Optional[str] = None
    ai_status: str = Field(default="PENDING")
    error_message: Optional[str] = None
    owner: Optional[User] = Relationship(back_populates="sessions")