# Step 1 – Overview: what is a web application made of?

No code in this step. This is the map for the rest of the workshop.

## The pieces

```
 ┌──────────────┐   HTTP request    ┌──────────────┐    SQL     ┌──────────────┐
 │   Frontend   │ ────────────────> │   Backend    │ ─────────> │   Database   │
 │ (browser)    │ <──────────────── │ (server)     │ <───────── │ (PostgreSQL) │
 │ HTML / React │  HTML or JSON     │ Python       │   rows     │              │
 └──────────────┘                   │ FastAPI      │            └──────────────┘
                                    └──────────────┘
```

- **Frontend**: what the user sees and clicks. Runs in the browser.
- **Backend**: receives requests, applies the business rules, talks to the database.
- **Database**: where the data lives permanently.
- **HTTP**: the language they speak. A request has a **method** (GET = read,
  POST = create, PUT = update, DELETE = delete), a **URL**, and maybe a
  **body**. The response has a **status code** (200 OK, 201 Created,
  400 Bad Request, 401 Unauthorized, 403 Forbidden, 404 Not Found, 500 Server Error).

## Compared with Softr

| In Softr | In this workshop |
|----------|------------------|
| Pages and blocks you drag | Frontend: HTML templates (steps 2–5), then React (step 7) |
| Logic, automations, actions | Backend: FastAPI + Python (steps 2–6) |
| Data source (Airtable / Softr DB) | PostgreSQL + SQLModel (steps 3–4) |
| User groups, visibility rules | Login, tokens and permissions (step 8) |

With code we have to build these pieces ourselves, but in exchange we have
total control over them.

## Our example: incident management for rental properties

- A **tenant** reports a problem in their property (form), receives an email,
  and can check the status.
- An **agent** sees all the incidents and updates their status (the tenant
  gets an email).

Tables: `Property` (address), `Incident` (title, description, status,
priority, created date, property), later `User` (email, password, role).

## Where does an application live? (hosting basics)

On your computer everything runs on `localhost`. To make it available on the
internet, each piece goes to a server ("hosting"):

| Piece | What it needs | Example services |
|-------|---------------|------------------|
| Frontend (React) | Static files (HTML, JS, CSS) | Vercel, Netlify, Cloudflare Pages |
| Backend (FastAPI) | A server that is always running Python | Render, Railway, Fly.io |
| Database | A managed PostgreSQL | Neon, Supabase, Render, Railway |

Words you will hear:

- **Domain**: the name (`myapp.com`). **DNS** translates it into the server's address.
- **HTTPS**: encrypted connection (the padlock). Hosting services give it for free.
- **Environment variables**: settings and secrets (database URL, keys) given to
  the server, not written in the code.
- **Deploy**: put a new version online. Usually automatic when you push to GitHub.

## The steps of this workshop

| Step | Folder | Topic |
|------|--------|-------|
| 1 | `step-01-overview` | This overview |
| 2 | `step-02-layers-html` | Backend in 3 layers, rendering HTML |
| 3 | `step-03-orm` | PostgreSQL with SQLModel (and raw SQL vs ORM) |
| 4 | `step-04-migrations` | Alembic migrations |
| 5 | `step-05-forms-crud` | HTML form and CRUD |
| 6 | `step-06-rest-api` | From HTML to a REST API |
| 7 | `step-07-react` | React frontend |
| 8 | `step-08-security` | Accounts, login, tokens and permissions |
| 9 | `step-09-wrap-up` | Summary and next steps |
