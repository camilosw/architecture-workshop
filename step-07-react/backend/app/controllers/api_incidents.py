"""CONTROLLERS layer (presentation layer) – REST API (JSON instead of HTML).

Look carefully: these controller functions call EXACTLY the same service
functions as the HTML controllers in incidents.py. The services and repositories did not
change at all. Only the "front door" is different.

REST conventions:
  GET    /api/incidents        -> list             200 OK
  GET    /api/incidents/{id}   -> one incident     200 OK / 404 Not Found
  POST   /api/incidents        -> create           201 Created / 400 Bad Request
  PUT    /api/incidents/{id}   -> update status    200 OK / 400 / 404
  DELETE /api/incidents/{id}   -> delete           204 No Content / 404
"""

from fastapi import APIRouter, HTTPException, status

from app.models import Incident, Property
from app.schemas import IncidentCreate, IncidentStatusUpdate
from app.services import incidents as incident_service
from app.services import properties as property_service

router = APIRouter(prefix="/api")


@router.get("/incidents", response_model=list[Incident])
def list_incidents():
    return incident_service.list_incidents()


@router.get("/incidents/{incident_id}", response_model=Incident)
def get_incident(incident_id: int):
    incident = incident_service.get_incident(incident_id)
    if incident is None:
        raise HTTPException(status_code=404, detail="Incident not found")
    return incident


@router.post("/incidents", response_model=Incident, status_code=status.HTTP_201_CREATED)
def create_incident(data: IncidentCreate):
    try:
        return incident_service.create_incident(
            data.property_id, data.title, data.description, data.priority
        )
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))


@router.put("/incidents/{incident_id}", response_model=Incident)
def update_incident_status(incident_id: int, data: IncidentStatusUpdate):
    try:
        incident = incident_service.change_status(incident_id, data.status)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))
    if incident is None:
        raise HTTPException(status_code=404, detail="Incident not found")
    return incident


@router.delete("/incidents/{incident_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_incident(incident_id: int):
    if not incident_service.delete_incident(incident_id):
        raise HTTPException(status_code=404, detail="Incident not found")
    # 204 = "done, nothing to send back"


@router.get("/properties", response_model=list[Property])
def list_properties():
    return property_service.list_properties()
