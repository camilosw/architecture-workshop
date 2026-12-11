# Step 3 – A real database with an ORM (SQLModel)

Goal: replace the in-memory list from step 2 with **PostgreSQL**, using an
**ORM** (Object-Relational Mapper): we work with Python classes and objects,
and SQLModel writes the SQL for us.

## What changed since step 2

| File | Change |
|------|--------|
| `app/database.py` | **New.** The engine (how to connect to PostgreSQL). |
| `app/models.py` | **New.** `Property` and `Incident` tables as Python classes. |
| `app/repositories/` | Now uses a `Session` to read/write the database. |
| `app/services/`, `app/routes/` | Small changes: incidents now belong to a property. |
| `app/seed.py` | **New.** Example data on first start. |
| `comparison/` | **New.** Raw SQL vs ORM, side by side. |

```
Property 1 ──── * Incident
(id, address)     (id, title, description, status, created_at, property_id)
```

> In this step the tables are created with `SQLModel.metadata.create_all()`
> when the app starts. That is OK for a demo, but it can't *change* an
> existing table. Step 4 fixes that with migrations.

## Run it

1. Start PostgreSQL (from the root of the repo): `docker compose up -d`. No Docker? Use Neon: see "Plan B" in the root README.
2. Then:

```bash
cd step-03-orm
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open http://localhost:8000. In the terminal you will see the SQL that
SQLModel generates (`echo=True` in `app/database.py`).

## SQL vs ORM

`comparison/raw_sql.py` and `comparison/orm_sqlmodel.py` do exactly the same
two things: create an incident, and list the incidents of a property.

```bash
python -m comparison.raw_sql
python -m comparison.orm_sqlmodel
```

| | Raw SQL (psycopg) | ORM (SQLModel) |
|--|--|--|
| You write | SQL strings | Python code |
| You get back | tuples: `row[0]`, `row[1]` | objects: `incident.title` |
| Typos in column names | Found when the query runs | Your editor can help you |
| Control / performance tuning | Total | Good, and you can still use SQL when needed |
| Change database engine | Rewrite SQL that differs | Mostly just change the URL |
