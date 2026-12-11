"""CONTROLLERS layer (presentation layer) – REST API for incidents, now protected with login.

Every controller function receives the logged-in user (Depends(get_current_user)) and
passes it to the service. The SERVICE decides what that user is allowed
to do (business rule), and the controller translates the answer to HTTP:

  ValueError       -> 400 Bad Request   (invalid data)
  PermissionError  -> 403 Forbidden     (logged in, but not allowed)
  None / False     -> 404 Not Found
  no/invalid token -> 401 Unauthorized  (handled by get_current_user)
"""

from fastapi import APIRouter, Depends, HTTPException, status

from app.models import Incident, Property, User
from app.controllers.dependencies import get_current_user
from app.schemas import IncidentCreate, IncidentStatusUpdate
from app.services import incidents as incident_service
from app.services import properties as property_service

router = APIRouter(prefix="/api")


@router.get("/incidents", response_model=list[Incident])
def list_incidents(user: User = Depends(get_current_user)):
    return incident_service.list_incidents(user)


@router.get("/incidents/{incident_id}", response_model=Incident)
def get_incident(incident_id: int, user: User = Depends(get_current_user)):
    try:
        incident = incident_service.get_incident(incident_id, user)
    except PermissionError as error:
        raise HTTPException(status_code=403, detail=str(error))
    if incident is None:
        raise HTTPException(status_code=404, detail="Incident not found")
    return incident


@router.post("/incidents", response_model=Incident, status_code=status.HTTP_201_CREATED)
def create_incident(data: IncidentCreate, user: User = Depends(get_current_user)):
    try:
        return incident_service.create_incident(
            user, data.property_id, data.title, data.description, data.priority
        )
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))


@router.put("/incidents/{incident_id}", response_model=Incident)
def update_incident_status(
    incident_id: int, data: IncidentStatusUpdate, user: User = Depends(get_current_user)
):
    try:
        incident = incident_service.change_status(incident_id, data.status, user)
    except PermissionError as error:
        raise HTTPException(status_code=403, detail=str(error))
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))
    if incident is None:
        raise HTTPException(status_code=404, detail="Incident not found")
    return incident


@router.delete("/incidents/{incident_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_incident(incident_id: int, user: User = Depends(get_current_user)):
    try:
        deleted = incident_service.delete_incident(incident_id, user)
    except PermissionError as error:
        raise HTTPException(status_code=403, detail=str(error))
    if not deleted:
        raise HTTPException(status_code=404, detail="Incident not found")


@router.get("/properties", response_model=list[Property])
def list_properties(user: User = Depends(get_current_user)):
    return property_service.list_properties()
