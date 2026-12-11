"""The SAME two operations written with raw SQL (psycopg).

Compare this file with orm_sqlmodel.py.

Run it (with the app started at least once, so the tables exist):
    uv run python -m comparison.raw_sql
"""

import psycopg

from app.database import DATABASE_URL as SQLALCHEMY_URL

# psycopg wants "postgresql://...", SQLAlchemy wants "postgresql+psycopg://..."
DATABASE_URL = SQLALCHEMY_URL.replace("postgresql+psycopg://", "postgresql://")


def create_incident(property_id: int, title: str, description: str):
    with psycopg.connect(DATABASE_URL) as conn:
        row = conn.execute(
            """
            INSERT INTO incident (title, description, status, created_at, property_id)
            VALUES (%s, %s, 'received', now(), %s)
            RETURNING id, title, status
            """,
            (title, description, property_id),  # never paste values into the SQL string!
        ).fetchone()
        conn.commit()
        return row  # a tuple: (id, title, status)


def list_incidents_of_property(property_id: int):
    with psycopg.connect(DATABASE_URL) as conn:
        return conn.execute(
            "SELECT id, title, status FROM incident WHERE property_id = %s ORDER BY id",
            (property_id,),
        ).fetchall()  # a list of tuples


if __name__ == "__main__":
    new = create_incident(1, "Light bulb broken (raw SQL)", "Hallway light.")
    print("Created:", new)
    for row in list_incidents_of_property(1):
        print(f"#{row[0]} {row[1]} [{row[2]}]")  # access by position: row[0], row[1]...
