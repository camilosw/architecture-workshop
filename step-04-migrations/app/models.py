"""MODELS: Python classes that map to database tables.

One class = one table. One attribute = one column.
"""

from datetime import datetime, timezone

from sqlmodel import Field, SQLModel


class Property(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    address: str


class Incident(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    title: str
    description: str
    status: str = "received"
    # New in step 4: added with a migration (alembic/versions/0002_...)
    priority: str = Field(default="normal")  # "low", "normal" or "high"
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    # Foreign key: every incident belongs to one property.
    property_id: int = Field(foreign_key="property.id")
