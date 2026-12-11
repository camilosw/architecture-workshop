"""Database connection.

Note: the tables are no longer created here. Alembic migrations do it
(see the alembic/ folder).

The "engine" knows HOW to connect to PostgreSQL. A "session" is one
conversation with the database (we open one, do some work, and close it).
"""

import os

from sqlmodel import create_engine

# Where is the database? We read it from an environment variable, with a
# default value that matches docker-compose.yml at the root of the repo.
DATABASE_URL = os.getenv(
    "DATABASE_URL", "postgresql+psycopg://workshop:workshop@localhost:5432/step06"
)

# Tip: add echo=True to see every SQL query in the terminal.
engine = create_engine(DATABASE_URL)

