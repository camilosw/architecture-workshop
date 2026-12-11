"""Business logic for properties."""

from app.models import Property
from app.repositories import properties as property_repository


def list_properties():
    return property_repository.get_all()


def get_property(property_id: int):
    return property_repository.get_by_id(property_id)


def create_property(address: str):
    return property_repository.add(Property(address=address))
