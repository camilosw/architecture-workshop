"""Example data so the app is not empty the first time we open it."""

from app.services import incidents as incident_service
from app.services import properties as property_service


def seed():
    if property_service.list_properties():
        return  # we already have data, do nothing

    flat = property_service.create_property("Calle 10 #20-30, Apt 101")
    house = property_service.create_property("Carrera 5 #12-45")
    incident_service.create_incident(flat.id, "Kitchen tap is leaking", "Water drips all night.")
    incident_service.create_incident(house.id, "Broken window", "The bedroom window does not close.")
