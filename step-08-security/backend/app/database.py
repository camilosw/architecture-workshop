"""Database connection.

The tables are created by Alembic migrations (see the alembic/ folder).

The "engine" knows HOW to connect to PostgreSQL. A "session" is one
conversation with the database (we open one, do some work, and close it).
"""

from sqlmodel import create_engine

from app.config import DATABASE_URL

# Tip: add echo=True to see every SQL query in the terminal.
engine = create_engine(DATABASE_URL)
