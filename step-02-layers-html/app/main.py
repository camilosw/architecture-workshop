"""Entry point of the application.

Run it with:  uv run uvicorn app.main:app --reload
Then open:    http://localhost:8000
"""

from fastapi import FastAPI

from app.controllers import incidents
from app.services import incidents as incident_service

app = FastAPI(title="Incident Manager")

# Plug the controllers (the "front door" of the app) into the application.
app.include_router(incidents.router)

# Create a couple of example incidents so the page is not empty.
# Notice that we go through the SERVICE, so the business rules apply
# (status "received" + simulated email).
incident_service.create_incident("Kitchen tap is leaking", "Water drips all night.")
incident_service.create_incident("Broken window", "The bedroom window does not close.")
