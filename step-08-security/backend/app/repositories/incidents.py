"""REPOSITORIES layer (data access).

This is the ONLY layer that talks to the database.
CRUD = Create, Read, Update, Delete.
"""

from sqlmodel import Session, select

from app.database import engine
from app.models import Incident


# --- Read ---

def get_all():
    with Session(engine) as session:
        statement = select(Incident).order_by(Incident.id)
        return session.exec(statement).all()


def get_by_property(property_id: int):
    with Session(engine) as session:
        statement = select(Incident).where(Incident.property_id == property_id)
        return session.exec(statement).all()


def get_by_user(user_id: int):
    with Session(engine) as session:
        statement = select(Incident).where(Incident.user_id == user_id).order_by(Incident.id)
        return session.exec(statement).all()


def get_by_id(incident_id: int):
    with Session(engine) as session:
        return session.get(Incident, incident_id)  # None if it doesn't exist


# --- Create ---

def add(incident: Incident):
    with Session(engine) as session:
        session.add(incident)
        session.commit()            # save the changes
        session.refresh(incident)   # reload it, now it has an id
        return incident


# --- Update ---

def update(incident: Incident):
    with Session(engine) as session:
        session.add(incident)
        session.commit()
        session.refresh(incident)
        return incident


# --- Delete ---

def delete(incident_id: int):
    with Session(engine) as session:
        incident = session.get(Incident, incident_id)
        if incident is None:
            return False
        session.delete(incident)
        session.commit()
        return True
