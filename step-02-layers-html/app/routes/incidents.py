"""ROUTES layer.

Job: receive the HTTP request, call the service, and return a response
(here, an HTML page built from a template).

Rule: routes only talk to SERVICES. They never touch the data directly.
"""

from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates

from app.services import incidents as incident_service

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


@router.get("/")
def list_incidents(request: Request):
    incidents = incident_service.list_incidents()
    return templates.TemplateResponse(
        request, "incidents_list.html", {"incidents": incidents}
    )
