"""MODELS: Python classes that map to database tables.

One class = one table. One attribute = one column.
"""

from datetime import datetime, timezone

from sqlmodel import Field, SQLModel


class Property(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    address: str


class User(SQLModel, table=True):
    # "user" is a reserved word in PostgreSQL, so we call the table "users".
    __tablename__ = "users"

    id: int | None = Field(default=None, primary_key=True)
    email: str = Field(unique=True, index=True)  # two users can't share an email
    hashed_password: str  # NEVER the real password, only its hash
    role: str = "tenant"  # "tenant" or "agent"


class Incident(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    title: str
    description: str
    status: str = "received"
    priority: str = Field(default="normal")  # "low", "normal" or "high"
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    # Foreign key: every incident belongs to one property.
    property_id: int = Field(foreign_key="property.id")
    # New in step 8: who reported it. Optional because old incidents have no owner.
    user_id: int | None = Field(default=None, foreign_key="users.id")
