"""Example data so the app is not empty the first time we open it."""

from app.services import incidents as incident_service
from app.services import properties as property_service


def seed():
    if property_service.list_properties():
        return  # we already have data, do nothing

    flat = property_service.create_property("Hauptstraße 12, 10115 Berlin")
    house = property_service.create_property("Gartenweg 5, 80331 München")
    incident_service.create_incident(flat.id, "Kitchen tap is leaking", "Water drips all night.")
    incident_service.create_incident(house.id, "Broken window", "The bedroom window does not close.")
