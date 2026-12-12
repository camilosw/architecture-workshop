"""CONTROLLERS layer (also called the presentation layer).

Job: receive the HTTP request, call the service, and build the response
(here, an HTML page built from a template).

Rule: controllers only talk to SERVICES. They never touch the database.

Controller vs route: a ROUTE is a method + URL (for example GET /).
The decorator @router.get("/") connects that route to the controller
function written right below it.

HTML forms can only send GET and POST, so "update" and "delete" use POST.

Pattern used after every successful POST: Post/Redirect/Get.
We answer with a redirect (303) to a normal page, so pressing F5 does not
send the form again.
"""

from fastapi import APIRouter, Form, HTTPException, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates

from app.services import incidents as incident_service
from app.services import properties as property_service

# include_in_schema=False: these HTML pages are hidden from /docs, so /docs
# only lists the JSON API (api_incidents.py).
router = APIRouter(include_in_schema=False)
templates = Jinja2Templates(directory="app/templates")


def get_incident_or_404(incident_id: int):
    incident = incident_service.get_incident(incident_id)
    if incident is None:
        raise HTTPException(status_code=404, detail="Incident not found")
    return incident


# --- List ---

@router.get("/")
def list_incidents(request: Request):
    incidents = incident_service.list_incidents()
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


# --- Create (tenant form) ---

@router.get("/incidents/new")
def new_incident_form(request: Request):
    return templates.TemplateResponse(
        request,
        "incident_form.html",
        {
            "properties": property_service.list_properties(),
            "priorities": incident_service.PRIORITIES,
            "error": None,
            "form": {},
        },
    )


@router.post("/incidents")
def create_incident(
    request: Request,
    property_id: int = Form(...),
    title: str = Form(...),
    description: str = Form(""),
    priority: str = Form("normal"),
):
    try:
        incident = incident_service.create_incident(property_id, title, description, priority)
    except ValueError as error:
        # Show the form again, with the error and what the user typed.
        return templates.TemplateResponse(
            request,
            "incident_form.html",
            {
                "properties": property_service.list_properties(),
                "priorities": incident_service.PRIORITIES,
                "error": str(error),
                "form": {"property_id": property_id, "title": title,
                         "description": description, "priority": priority},
            },
            status_code=400,
        )
    return RedirectResponse(f"/incidents/{incident.id}", status_code=303)


# --- Detail ---

@router.get("/incidents/{incident_id}")
def incident_detail(request: Request, incident_id: int):
    incident = get_incident_or_404(incident_id)
    property = property_service.get_property(incident.property_id)
    return templates.TemplateResponse(
        request,
        "incident_detail.html",
        {"incident": incident, "property": property, "statuses": incident_service.STATUSES},
    )


# --- Update status (agent) ---

@router.post("/incidents/{incident_id}/status")
def change_status(incident_id: int, status: str = Form(...)):
    try:
        incident = incident_service.change_status(incident_id, status)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))
    if incident is None:
        raise HTTPException(status_code=404, detail="Incident not found")
    return RedirectResponse(f"/incidents/{incident_id}", status_code=303)


# --- Delete (with confirmation page) ---

@router.get("/incidents/{incident_id}/delete")
def confirm_delete(request: Request, incident_id: int):
    incident = get_incident_or_404(incident_id)
    return templates.TemplateResponse(request, "incident_confirm_delete.html", {"incident": incident})


@router.post("/incidents/{incident_id}/delete")
def delete_incident(incident_id: int):
    if not incident_service.delete_incident(incident_id):
        raise HTTPException(status_code=404, detail="Incident not found")
    return RedirectResponse("/", status_code=303)
