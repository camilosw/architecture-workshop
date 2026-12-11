# Step 9 – Wrap-up and next steps

## What we built

```
React (step 7-8)
   │  fetch + JSON + token
   ▼
controllers/   presentation: HTML pages (steps 2-5) or JSON API (step 6+), login check (step 8)
   ▼
services/      business logic: status "received", validation, emails, permissions
   ▼
repositories/  data access: the only layer that talks to the database
   ▼
PostgreSQL     tables described by SQLModel models, changed with Alembic migrations
```

The main lessons:

1. **Separate responsibilities in layers.** In step 6 we added a whole API
   without touching services or repositories.
2. **Business rules live in the service layer**, in one place, for every
   kind of client (HTML, React, mobile...).
3. **The database changes through migrations**, saved in Git.
4. **The frontend is just another client** of the API. Security is enforced
   in the backend, never only in the frontend.

## Next steps for the real app

### Real emails
Replace `send_email()` in `app/services/incidents.py` with a provider such as
[Resend](https://resend.com) or [SendGrid](https://sendgrid.com). Only that
function changes. Put the API key in `.env`.

### Tenant status page
A page where the tenant sees the history of their incident (received → in
progress → resolved, with dates). Idea: a new table `IncidentUpdate`
(incident_id, status, comment, created_at) + a migration, written by
`change_status()`.

### Agent tools
- Filters: by status, priority, property (`GET /api/incidents?status=received`).
- Sort by priority and date, search by text.
- Assign an incident to an agent.
- Photos attached to an incident (file storage, e.g. S3 / Cloudflare R2 / Supabase Storage).

### Quality
- Automated tests with `pytest` and FastAPI's `TestClient`.
- Pagination when there are many incidents.

### Deployment
| Piece | Option |
|-------|--------|
| Database | [Neon](https://neon.tech) or [Supabase](https://supabase.com) (managed PostgreSQL, free tier) |
| Backend | [Render](https://render.com) or [Railway](https://railway.app): connect the GitHub repo, set `DATABASE_URL` and `SECRET_KEY` as environment variables, start command `uvicorn app.main:app --host 0.0.0.0 --port $PORT`, run `alembic upgrade head` on each deploy |
| Frontend | [Vercel](https://vercel.com): connect the repo, root folder `frontend/`, build `npm run build` |

Before going live: change `API_URL` in `frontend/src/api.js` to the
backend's public URL (better: read it from a `VITE_API_URL` environment
variable), and add the frontend's URL to `allow_origins` (CORS) in
`app/main.py`.
