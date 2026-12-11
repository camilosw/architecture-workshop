"""SERVICES layer (business logic).

Business rules:
  - Every new incident starts with the status "received".
  - Title must have at least 5 characters, description is required,
    the property must exist.
  - The tenant gets an email when an incident is created and when its
    status changes.

Rule: services only talk to REPOSITORIES. They don't know about HTTP,
HTML or databases.
"""

from app.models import Incident
from app.repositories import incidents as incident_repository
from app.repositories import properties as property_repository

STATUSES = ["received", "in_progress", "resolved"]
PRIORITIES = ["low", "normal", "high"]


def send_email(to: str, subject: str, body: str):
    # In a real app we would use an email provider (Resend, SendGrid...).
    # For the workshop we just print the email in the terminal.
    print(f"\n--- SIMULATED EMAIL ---\nTo: {to}\nSubject: {subject}\n{body}\n-----------------------\n")


def list_incidents():
    return incident_repository.get_all()


def list_incidents_of_property(property_id: int):
    return incident_repository.get_by_property(property_id)


def get_incident(incident_id: int):
    return incident_repository.get_by_id(incident_id)


def create_incident(property_id: int, title: str, description: str, priority: str = "normal"):
    # 1. Validate (business rules). If something is wrong we raise an error
    #    with a message the user can understand. The controller will show it.
    title = title.strip()
    description = description.strip()
    if len(title) < 5:
        raise ValueError("The title must have at least 5 characters.")
    if not description:
        raise ValueError("Please describe the problem.")
    if priority not in PRIORITIES:
        raise ValueError(f"Priority must be one of: {', '.join(PRIORITIES)}.")
    if property_repository.get_by_id(property_id) is None:
        raise ValueError("The selected property does not exist.")

    # 2. Save
    incident = Incident(
        property_id=property_id,
        title=title,
        description=description,
        priority=priority,
        status="received",  # business rule: new incidents always start here
    )
    saved = incident_repository.add(incident)

    # 3. Notify
    send_email(
        to="tenant@example.com",
        subject=f"We received your incident #{saved.id}",
        body=f"Title: {saved.title}\nStatus: {saved.status}",
    )
    return saved


def change_status(incident_id: int, new_status: str):
    if new_status not in STATUSES:
        raise ValueError(f"Status must be one of: {', '.join(STATUSES)}.")
    incident = incident_repository.get_by_id(incident_id)
    if incident is None:
        return None

    incident.status = new_status
    saved = incident_repository.update(incident)
    send_email(
        to="tenant@example.com",
        subject=f"Your incident #{saved.id} was updated",
        body=f"Title: {saved.title}\nNew status: {saved.status}",
    )
    return saved


def delete_incident(incident_id: int):
    return incident_repository.delete(incident_id)  # True if it was deleted
