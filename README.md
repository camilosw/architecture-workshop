# Architecture Workshop – Incident Manager

Example code for a beginner workshop on **web application architecture**.

We build, step by step, a small app to manage incidents in rental
properties: tenants report problems, agents update their status, and
everybody gets (simulated) emails.

**Stack:** Python · FastAPI · SQLModel · Alembic · PostgreSQL · Jinja2 · React (Vite) · JWT

## How this repository is organized

Each step is a folder with a **complete, runnable copy** of the app at that
point. To see what changed between two steps, compare the folders (for
example in VS Code: select both folders → right click → *Compare*), or:

```bash
diff -r step-05-forms-crud/app step-06-rest-api/app
```

| Step | Folder | Topic |
|------|--------|-------|
| 1 | [step-01-overview](step-01-overview/) | The big picture: frontend, backend, database, HTTP, hosting |
| 2 | [step-02-layers-html](step-02-layers-html/) | Backend in 3 layers (routes / services / repositories) rendering HTML |
| 3 | [step-03-orm](step-03-orm/) | PostgreSQL with SQLModel + raw SQL vs ORM comparison |
| 4 | [step-04-migrations](step-04-migrations/) | Alembic migrations (create tables, add a column, downgrade) |
| 5 | [step-05-forms-crud](step-05-forms-crud/) | HTML form, validation, list / detail / update / delete |
| 6 | [step-06-rest-api](step-06-rest-api/) | The same app as a REST API (only the routes change) |
| 7 | [step-07-react](step-07-react/) | React frontend using the API |
| 8 | [step-08-security](step-08-security/) | Accounts, password hashing, JWT login, roles |
| 9 | [step-09-wrap-up](step-09-wrap-up/) | Summary and next steps (emails, deployment...) |

Every folder has its own `README.md` with what's new and how to run it.

## What you need

- **Python 3.12+** – https://www.python.org/downloads/
- **Node.js 20+** (steps 7 and 8) – https://nodejs.org/
- **Docker Desktop** (for PostgreSQL) – https://www.docker.com/products/docker-desktop/
- A code editor, e.g. **VS Code**

## Start the database

From the root of this repository:

```bash
docker compose up -d
```

This starts PostgreSQL on `localhost:5432` (user `workshop`, password
`workshop`) with **one database per step** (`step03` ... `step08`), so the
steps don't interfere with each other.

```bash
docker compose down       # stop it (data is kept)
docker compose down -v    # stop it and DELETE all the data (fresh start)
```

> Don't have Docker? Install PostgreSQL directly, create a user `workshop`
> with password `workshop`, and run the SQL in `db-init/create-databases.sql`.
> Or set the `DATABASE_URL` environment variable to any PostgreSQL you have.

## Run a step

Each step is independent. In general:

```bash
cd step-05-forms-crud
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
alembic upgrade head             # from step 4 on
uvicorn app.main:app --reload
```

Then open http://localhost:8000. See each step's README for the details.
