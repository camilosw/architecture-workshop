# Step 4 – Changing the database safely with migrations (Alembic)

Goal: learn how to **create and change tables** in a controlled way.

In step 3, `create_all()` created the tables, but it can't *modify* a table
that already exists. In real life the database changes all the time (new
columns, new tables) and it already has data that we can't lose.

A **migration** is a small Python file that describes one change to the
database: how to apply it (`upgrade`) and how to undo it (`downgrade`).
Migrations are saved in Git, so everybody (and every server) applies the
same changes in the same order.

## What changed since step 3

| File | Change |
|------|--------|
| `alembic.ini`, `alembic/env.py` | **New.** Alembic configuration (created with `alembic init alembic`, then `env.py` simplified). |
| `alembic/versions/0001_...py` | **New.** First migration: creates `property` and `incident`. |
| `alembic/versions/0002_...py` | **New.** Adds the `priority` column to `incident`. |
| `app/models.py` | New field `priority`. |
| `app/database.py`, `app/main.py` | No more `create_all()`: Alembic owns the tables now. |

## Run it

PostgreSQL must be running (`docker compose up -d` at the root of the repo, or a Neon database in `.env`: see the root README).

```bash
cd step-04-migrations
uv sync                          # first time: installs Python 3.12 and the libraries
uv run alembic upgrade head      # apply all the migrations
uv run uvicorn app.main:app --reload
```

## Play with the migrations

```bash
uv run alembic history          # list of migrations
uv run alembic current          # which migration the database is on

uv run alembic downgrade -1     # undo the last migration (priority disappears)
uv run alembic current          # -> 0001
uv run alembic upgrade head     # apply everything again (priority comes back)
```

Check the table at any moment:

```bash
docker compose exec db psql -U workshop -d step04 -c '\d incident'
```

## How the second migration was made

1. Add `priority` to the `Incident` model in `app/models.py`.
2. Ask Alembic to compare the models with the database and write the migration:
   ```bash
   uv run alembic revision --autogenerate -m "add priority to incident"
   ```
3. **Always read the generated file.** Here we had to add
   `server_default='normal'` by hand, so the incidents that already existed
   get a value.
4. `alembic upgrade head`.
