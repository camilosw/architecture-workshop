"""Database connection.

Note: the tables are no longer created here. Alembic migrations do it
(see the alembic/ folder).

The "engine" knows HOW to connect to PostgreSQL. A "session" is one
conversation with the database (we open one, do some work, and close it).
"""

import os

from dotenv import load_dotenv
from sqlmodel import create_engine

load_dotenv()  # reads the .env file in this folder, if it exists

# Where is the database? We read it from the DATABASE_URL variable (.env file),
# with a default value that matches docker-compose.yml at the root of the repo.
DATABASE_URL = os.getenv(
    "DATABASE_URL", "postgresql+psycopg://workshop:workshop@localhost:5432/step04"
)

# Tip: add echo=True to see every SQL query in the terminal.
engine = create_engine(DATABASE_URL)

