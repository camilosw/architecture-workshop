"""SCHEMAS: the shape of the JSON that the API receives and sends.

SQLModel classes WITHOUT table=True: not tables, just descriptions of data.
"""

from sqlmodel import SQLModel


class IncidentCreate(SQLModel):
    property_id: int
    title: str
    description: str
    priority: str = "normal"


class IncidentStatusUpdate(SQLModel):
    status: str


# --- Users and login (new in step 8) ---

class UserCredentials(SQLModel):
    """What the user sends to register or to log in."""
    email: str
    password: str


class UserPublic(SQLModel):
    """What we send back about a user. Notice: NO password hash here!"""
    id: int
    email: str
    role: str


class Token(SQLModel):
    access_token: str
    token_type: str = "bearer"
