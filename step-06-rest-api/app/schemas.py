"""SCHEMAS: the shape of the JSON that the API receives.

They are SQLModel classes too, but WITHOUT table=True: they are not tables,
just a description of the data. FastAPI uses them to:
  - validate the JSON that arrives (wrong types -> automatic 422 error),
  - document the API in /docs.

To send data back we reuse the table models (Incident, Property).
"""

from sqlmodel import SQLModel


class IncidentCreate(SQLModel):
    property_id: int
    title: str
    description: str
    priority: str = "normal"


class IncidentStatusUpdate(SQLModel):
    status: str
