"""Database connection.

The "engine" knows HOW to connect to PostgreSQL. A "session" is one
conversation with the database (we open one, do some work, and close it).
"""

import os

from sqlmodel import SQLModel, create_engine

# Where is the database? We read it from an environment variable, with a
# default value that matches docker-compose.yml at the root of the repo.
DATABASE_URL = os.getenv(
    "DATABASE_URL", "postgresql+psycopg://workshop:workshop@localhost:5432/step03"
)

# echo=True prints every SQL query in the terminal: great for learning!
engine = create_engine(DATABASE_URL, echo=True)


def create_db_and_tables():
    # Imports the models so SQLModel knows which tables exist.
    from app import models  # noqa: F401

    SQLModel.metadata.create_all(engine)
