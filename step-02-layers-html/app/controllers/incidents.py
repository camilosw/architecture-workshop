"""CONTROLLERS layer (also called the presentation layer).

Job: receive the HTTP request, call the service, and build the response
(here, an HTML page built from a template).

Rule: controllers only talk to SERVICES. They never touch the data directly.

Controller vs route: a ROUTE is a method + URL (for example GET /).
The decorator @router.get("/") connects that route to the controller
function written right below it.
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
