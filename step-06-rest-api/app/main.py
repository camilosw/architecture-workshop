"""Entry point of the application.

Run it with:  uv run uvicorn app.main:app --reload
Then open:    http://localhost:8000        (HTML pages, like step 5)
              http://localhost:8000/docs   (the REST API, interactive docs)
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.controllers import api_incidents, incidents
from app.seed import seed


@asynccontextmanager
async def lifespan(app: FastAPI):
    # This runs once, when the server starts.
    # The tables are created by Alembic: run `alembic upgrade head` first.
    seed()                  # adds example data if the database is empty
    yield


app = FastAPI(title="Incident Manager", lifespan=lifespan)

# CORS: browsers block a page from one address (our React app on
# http://localhost:5173) calling an API on another address (this server on
# http://localhost:8000) unless the API says it's allowed.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(incidents.router)      # HTML pages
app.include_router(api_incidents.router)  # JSON API under /api
