"""Entry point of the application.

Run it with:  uv run uvicorn app.main:app --reload
Then open:    http://localhost:8000
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.controllers import incidents
from app.seed import seed


@asynccontextmanager
async def lifespan(app: FastAPI):
    # This runs once, when the server starts.
    # The tables are created by Alembic: run `alembic upgrade head` first.
    seed()                  # adds example data if the database is empty
    yield


app = FastAPI(title="Incident Manager", lifespan=lifespan)
app.include_router(incidents.router)
