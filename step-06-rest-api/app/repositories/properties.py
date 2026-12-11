"""Data access for properties."""

from sqlmodel import Session, select

from app.database import engine
from app.models import Property


def get_all():
    with Session(engine) as session:
        return session.exec(select(Property).order_by(Property.id)).all()


def get_by_id(property_id: int):
    with Session(engine) as session:
        return session.get(Property, property_id)


def add(property: Property):
    with Session(engine) as session:
        session.add(property)
        session.commit()
        session.refresh(property)
        return property
