"""Example data so the app is not empty the first time we open it."""

from app.services import properties as property_service


def seed():
    if property_service.list_properties():
        return  # we already have data, do nothing

    property_service.create_property("Hauptstraße 12, 10115 Berlin")
    property_service.create_property("Gartenweg 5, 80331 München")
