"""Example data so the app is not empty the first time we open it."""

from app.services import properties as property_service


def seed():
    if property_service.list_properties():
        return  # we already have data, do nothing

    property_service.create_property("Calle 10 #20-30, Apt 101")
    property_service.create_property("Carrera 5 #12-45")
