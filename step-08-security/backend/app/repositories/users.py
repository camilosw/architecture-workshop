"""Data access for users."""

from sqlmodel import Session, select

from app.database import engine
from app.models import User


def get_by_id(user_id: int):
    with Session(engine) as session:
        return session.get(User, user_id)


def get_by_email(email: str):
    with Session(engine) as session:
        return session.exec(select(User).where(User.email == email)).first()


def add(user: User):
    with Session(engine) as session:
        session.add(user)
        session.commit()
        session.refresh(user)
        return user
