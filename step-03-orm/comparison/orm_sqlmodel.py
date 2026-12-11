"""The SAME two operations written with the ORM (SQLModel).

Compare this file with raw_sql.py.

Run it (with the app started at least once, so the tables exist):
    uv run python -m comparison.orm_sqlmodel
"""

from sqlmodel import Session, select

from app.database import engine
from app.models import Incident


def create_incident(property_id: int, title: str, description: str):
    with Session(engine) as session:
        incident = Incident(property_id=property_id, title=title, description=description)
        session.add(incident)
        session.commit()
        session.refresh(incident)
        return incident  # a Python object: incident.id, incident.title...


def list_incidents_of_property(property_id: int):
    with Session(engine) as session:
        statement = select(Incident).where(Incident.property_id == property_id).order_by(Incident.id)
        return session.exec(statement).all()  # a list of Incident objects


if __name__ == "__main__":
    new = create_incident(1, "Light bulb broken (ORM)", "Hallway light.")
    print("Created:", new)
    for incident in list_incidents_of_property(1):
        print(f"#{incident.id} {incident.title} [{incident.status}]")  # access by name
