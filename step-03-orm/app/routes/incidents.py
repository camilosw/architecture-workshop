"""ROUTES layer.

Job: receive the HTTP request, call the service, and return a response
(here, an HTML page built from a template).

Rule: routes only talk to SERVICES. They never touch the database.
"""

from fastapi import APIRouter, HTTPException, Request
from fastapi.templating import Jinja2Templates

from app.services import incidents as incident_service
from app.services import properties as property_service

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


@router.get("/")
def list_incidents(request: Request):
    incidents = incident_service.list_incidents()
    # A dictionary {property_id: property} to show the address of each incident.
    properties = {p.id: p for p in property_service.list_properties()}
    return templates.TemplateResponse(
        request,
        "incidents_list.html",
        {"incidents": incidents, "properties": properties},
    )


@router.get("/properties/{property_id}")
def property_incidents(request: Request, property_id: int):
    property = property_service.get_property(property_id)
    if property is None:
        raise HTTPException(status_code=404, detail="Property not found")
    incidents = incident_service.list_incidents_of_property(property_id)
    return templates.TemplateResponse(
        request,
        "property_incidents.html",
        {"property": property, "incidents": incidents},
    )
