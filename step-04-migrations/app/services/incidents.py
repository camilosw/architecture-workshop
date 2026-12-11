"""SERVICES layer (business logic).

Business rules:
  - Every new incident starts with the status "received".
  - When an incident is created, the tenant gets an email.

Rule: services only talk to REPOSITORIES. They don't know about HTTP,
HTML or databases.
"""

from app.models import Incident
from app.repositories import incidents as incident_repository


def send_email(to: str, subject: str, body: str):
    # In a real app we would use an email provider (Resend, SendGrid...).
    # For the workshop we just print the email in the terminal.
    print(f"\n--- SIMULATED EMAIL ---\nTo: {to}\nSubject: {subject}\n{body}\n-----------------------\n")


def list_incidents():
    return incident_repository.get_all()


def list_incidents_of_property(property_id: int):
    return incident_repository.get_by_property(property_id)


def create_incident(property_id: int, title: str, description: str):
    incident = Incident(
        property_id=property_id,
        title=title,
        description=description,
        status="received",  # business rule: new incidents always start here
    )
    saved = incident_repository.add(incident)
    send_email(
        to="tenant@example.com",
        subject=f"We received your incident #{saved.id}",
        body=f"Title: {saved.title}\nStatus: {saved.status}",
    )
    return saved
