"""REPOSITORIES layer (data access).

This is the ONLY layer that talks to the database. Compare it with step 2:
the functions have the same job, but now the data lives in PostgreSQL.

Every function opens a Session (a conversation with the database), does its
work and closes it automatically thanks to "with".
"""

from sqlmodel import Session, select

from app.database import engine
from app.models import Incident


def get_all():
    with Session(engine) as session:
        statement = select(Incident).order_by(Incident.id)
        return session.exec(statement).all()


def get_by_property(property_id: int):
    with Session(engine) as session:
        statement = select(Incident).where(Incident.property_id == property_id)
        return session.exec(statement).all()


def add(incident: Incident):
    with Session(engine) as session:
        session.add(incident)
        session.commit()            # save the changes
        session.refresh(incident)   # reload it, now it has an id
        return incident
