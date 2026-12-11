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
| 2 | [step-02-layers-html](step-02-layers-html/) | Backend in 3 layers (controllers / services / repositories) rendering HTML |
| 3 | [step-03-orm](step-03-orm/) | PostgreSQL with SQLModel + raw SQL vs ORM comparison |
| 4 | [step-04-migrations](step-04-migrations/) | Alembic migrations (create tables, add a column, downgrade) |
| 5 | [step-05-forms-crud](step-05-forms-crud/) | HTML form, validation, list / detail / update / delete |
| 6 | [step-06-rest-api](step-06-rest-api/) | The same app as a REST API (only the controllers change) |
| 7 | [step-07-react](step-07-react/) | React frontend using the API |
| 8 | [step-08-security](step-08-security/) | Accounts, password hashing, JWT login, roles |
| 9 | [step-09-wrap-up](step-09-wrap-up/) | Summary and next steps (emails, deployment...) |

Every folder has its own `README.md` with what's new and how to run it.

## What you need

- **uv** – installs and manages Python for you (see below). You don't need to install Python yourself.
- **Node.js 20+** (steps 7 and 8) – https://nodejs.org/
- **Docker Desktop** (for PostgreSQL, Plan A) **or** a free **Neon** account (Plan B) – see [The database](#the-database-postgresql)
- A code editor, e.g. **VS Code**

## Python with uv

Computers often have an old Python already installed (for example, macOS
comes with Python 3.9), and that causes errors. To avoid it we use
[**uv**](https://docs.astral.sh/uv/): a tool that downloads the right Python
version and the libraries for each step, automatically.

**Install uv** (only once):

- **macOS, Linux or Windows with WSL** – in a terminal:
  ```bash
  curl -LsSf https://astral.sh/uv/install.sh | sh
  ```
- **Windows (PowerShell)**:
  ```powershell
  powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
  ```

Then **close and open the terminal again**, and check it:

```bash
uv --version
```

**How we use it** (inside a step's folder):

| Command | What it does |
|---------|--------------|
| `uv sync` | Installs the Python version in `.python-version` (3.12) and the libraries listed in `pyproject.toml`, in a private `.venv` folder |
| `uv run <command>` | Runs a command with that Python and those libraries, e.g. `uv run uvicorn app.main:app --reload` |

Each step folder has:

- `pyproject.toml` – the list of libraries the step needs (like a shopping list).
- `.python-version` – which Python to use (3.12).
- `uv.lock` – the exact version of every library, so everybody gets the same thing.

You never need to "activate" anything: just put `uv run` in front of the command.

## The database (PostgreSQL)

From step 3 on, the app needs a PostgreSQL database. Choose **one** option:

- **Plan A – Docker** (on your computer, works offline).
- **Plan B – Neon** (in the cloud, free, nothing to install).

### Plan A – Docker

**What is Docker?** A program that runs other programs inside "containers":
ready-made boxes that include everything they need. With one command we get
a PostgreSQL server, without installing PostgreSQL itself.
`docker-compose.yml` (at the root of this repo) is the "recipe" that says
which container we want and how to configure it.

**1. Install Docker Desktop** (only once)

- Download it from https://www.docker.com/products/docker-desktop/ and install it.
- Windows: if the installer asks to enable **WSL 2**, say yes and restart the computer.
- Open **Docker Desktop** and wait until it says *Engine running*
  (the whale icon stops moving). Docker Desktop must be open every time
  you use the database.
- Check it in a terminal:
  ```bash
  docker --version
  ```

**2. Start the database**

In a terminal, from the root of this repository (the folder with `docker-compose.yml`):

```bash
docker compose up -d
```

- The first time it downloads PostgreSQL (a few minutes).
- `-d` = "detached": it keeps running in the background and gives you the terminal back.
- It creates PostgreSQL on `localhost:5432` (user `workshop`, password
  `workshop`) with **one database per step** (`step03` ... `step08`), so the
  steps don't interfere with each other.
- That's all: the code of each step already points to this database.

**3. Useful commands**

```bash
docker compose ps         # is it running?
docker compose logs db    # see PostgreSQL's messages (if something fails)
docker compose down       # stop it (your data is kept)
docker compose down -v    # stop it and DELETE all the data (fresh start)
```

You can also see the container, and start or stop it, in the Docker Desktop window.

**Common problems**

- *"Cannot connect to the Docker daemon"* → Docker Desktop is not open yet.
- *"port 5432 is already allocated"* → there is already a PostgreSQL installed
  on your computer using that port. Stop it, or use Plan B.

### Plan B – A free PostgreSQL in the cloud (Neon)

If Docker doesn't work on your computer, use [Neon](https://neon.tech): a
PostgreSQL in the cloud, free, with nothing to install. The code doesn't
change at all, only the address of the database (`DATABASE_URL`).

1. Create a free account at https://neon.tech and create a **project**.
2. Create one database per step, so they don't interfere: in the Neon console,
   open your branch (usually `main`), go to the **Databases** tab, click
   **New database** and create `step03`, `step04`, ... `step08`
   (only the ones you need).
3. Click **Connect**, choose the database (e.g. `step05`) and copy the
   connection string. It looks like this:
   ```
   postgresql://neondb_owner:AbC123@ep-cool-name-123456.eu-central-1.aws.neon.tech/step05?sslmode=require
   ```
4. In the step's folder (for example `step-05-forms-crud/`; in steps 7 and 8,
   the `backend/` folder) copy `.env.example` to a new file called `.env`.
5. In `.env`, set `DATABASE_URL` to the connection string, changing the
   beginning from `postgresql://` to **`postgresql+psycopg://`** (this tells
   Python which driver to use):
   ```
   DATABASE_URL=postgresql+psycopg://neondb_owner:AbC123@ep-cool-name-123456.eu-central-1.aws.neon.tech/step05?sslmode=require
   ```
6. Run the step as usual. Repeat steps 3–5 for each step folder.

> `.env` contains your password: it is in `.gitignore`, so it never goes to GitHub.
> Bonus: this is exactly how the app will connect to its database when it is
> deployed on the internet (see step 9).

## Run a step

Each step is independent. In general:

```bash
cd step-05-forms-crud
uv sync                          # first time: installs Python 3.12 and the libraries
uv run alembic upgrade head      # from step 4 on
uv run uvicorn app.main:app --reload
```

Then open http://localhost:8000. See each step's README for the details.
