# Step 8 – Security: accounts, login and permissions

Goal: know **who** is using the app (authentication) and decide **what** they
can do (authorization).

- A **tenant** creates an account, logs in, reports incidents and sees **only their own**.
- An **agent** sees **all** incidents, changes their status and deletes them.

## The flow

```
1. Register   POST /api/register {email, password}  -> password is HASHED and saved
2. Log in     POST /api/login    {email, password}  -> the API answers with a TOKEN (JWT)
3. React saves the token (localStorage)
4. Every request sends it:  Authorization: Bearer <token>
5. get_current_user reads the token -> knows the user -> the SERVICE checks permissions
```

## What changed since step 7

**Backend**

| File | Change |
|------|--------|
| `app/models.py` | New `User` table (email, hashed_password, role). `Incident.user_id` = who reported it. |
| `alembic/versions/0003_...py` | Migration: creates `users`, adds `incident.user_id`. |
| `app/config.py`, `.env.example` | Secrets (`SECRET_KEY`) come from `.env`, never from the code. |
| `app/services/auth.py` | Hash/verify passwords (bcrypt), create/read tokens (JWT), register, login. |
| `app/repositories/users.py` | Read/save users. |
| `app/controllers/dependencies.py` | `get_current_user`: reads the `Authorization` header. 401 if missing/invalid. |
| `app/controllers/api_auth.py` | `POST /api/register`, `POST /api/login`, `GET /api/me`. |
| `app/services/incidents.py` | **Permission rules** (tenant sees own, agent sees all; only agents update/delete). |
| `app/controllers/api_incidents.py` | Every endpoint requires a logged-in user; `PermissionError` → **403**. |
| `app/create_agent.py` | Create an agent account from the terminal. |

The HTML pages from steps 2–6 were removed: from now on the React app is
the user interface.

**Frontend**

- `src/api.js`: saves the token and `apiFetch()` adds it to every request.
- `src/components/LoginForm.jsx`: log in / create account.
- `src/App.jsx`: shows the login form if there is no user, "Log out" button, different view for tenants and agents.
- `src/components/IncidentCard.jsx`: agents get a status dropdown and a delete button.

## Where does each rule live?

| Rule | Layer | Why |
|------|-------|-----|
| "You must be logged in" | controllers (`get_current_user`) | It is about HTTP: reading a header |
| "Tenants only see their own incidents" | **services** | It is a *business* rule |
| "Only agents change status" | **services** | Same. React hides the buttons, but that is only comfort: **the real protection is in the backend** |

## Important security ideas

- **Never save passwords**, only their hash (bcrypt is slow on purpose, to make guessing expensive).
- **Same error** for "email doesn't exist" and "wrong password", so attackers can't discover emails.
- The JWT is **signed**, not encrypted: anyone can read it (try pasting it in https://jwt.io),
  but nobody can change it without `SECRET_KEY`. Don't put secrets inside it.
- Tokens **expire** (`ACCESS_TOKEN_EXPIRE_MINUTES`).
- `.env` is in `.gitignore`. Commit `.env.example` (without real secrets) instead.
- Public registration always creates **tenants**. Agents are created by an admin.

## Run it (two terminals)

PostgreSQL must be running (`docker compose up -d` at the root of the repo, or a Neon database in `.env`: see the root README).

Terminal 1 – backend:

```bash
cd step-08-security/backend
uv sync                          # first time: installs Python 3.12 and the libraries
cp .env.example .env             # then edit .env and set a SECRET_KEY
uv run alembic upgrade head
uv run python -m app.create_agent agent@example.com agentpass123
uv run uvicorn app.main:app --reload
```

Terminal 2 – frontend:

```bash
cd step-08-security/frontend
npm install
npm run dev
```

Open http://localhost:5173:

1. Create an account (you'll be a tenant) and report an incident.
2. Log out, create a second tenant: they can't see the first tenant's incidents.
3. Log in as `agent@example.com`: you see everything and can change status / delete.

In http://localhost:8000/docs, use the **Authorize** button and paste a token
from `/api/login` to try the protected endpoints.
