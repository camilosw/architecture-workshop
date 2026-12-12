# Step 6 – From HTML to a REST API

Goal: offer the same functionality as **JSON**, so that other programs (a
React app, a mobile app...) can use it.

## The key lesson

```
                 ┌── controllers/incidents.py      (HTML, step 5)  ──┐
Browser / React ─┤                                              ├─> services/ ─> repositories/ ─> DB
                 └── controllers/api_incidents.py  (JSON, NEW)     ──┘
```

**Only the controllers (presentation layer) changed.** Same kind of
controller as before, it just returns JSON instead of HTML. `services/` and `repositories/` are
exactly the same files as in step 5. Check it yourself:

```bash
diff -r ../step-05-forms-crud/app/services     app/services
diff -r ../step-05-forms-crud/app/repositories app/repositories
```

(no output = identical). The business rules (status "received", validation,
emails) work the same for HTML and for the API, because they live in the
service. That is the reward for separating layers.

## Endpoints

| Method | URL | Body (JSON) | Success | Errors |
|--------|-----|-------------|---------|--------|
| GET | `/api/incidents` | – | 200 + list | |
| GET | `/api/incidents/{id}` | – | 200 + incident | 404 |
| POST | `/api/incidents` | `{"property_id": 1, "title": "...", "description": "...", "priority": "high"}` | **201** + incident | 400 (business rule), 422 (wrong JSON) |
| PUT | `/api/incidents/{id}` | `{"status": "in_progress"}` | 200 + incident | 400, 404 |
| DELETE | `/api/incidents/{id}` | – | **204** (empty) | 404 |
| GET | `/api/properties` | – | 200 + list | |

## What's new

- `app/schemas.py`: SQLModel classes **without** `table=True` that describe the JSON we accept.
- `app/controllers/api_incidents.py`: the API controllers.
- `app/main.py`: registers the API and enables **CORS** for the React app (step 7).
- `app/controllers/incidents.py`: one small change, `APIRouter(include_in_schema=False)`,
  so the HTML pages don't appear in `/docs` (there they would answer with HTML, not JSON).

## Run it

PostgreSQL must be running (`docker compose up -d` at the root of the repo, or a Neon database in `.env`: see the root README).

```bash
cd step-06-rest-api
uv sync                          # first time: installs Python 3.12 and the libraries
uv run alembic upgrade head
uv run uvicorn app.main:app --reload
```

Open **http://localhost:8000/docs**: FastAPI generates interactive
documentation where you can try every endpoint ("Try it out").

Or from the terminal:

```bash
curl http://localhost:8000/api/incidents
curl -X POST http://localhost:8000/api/incidents \
     -H "Content-Type: application/json" \
     -d '{"property_id": 1, "title": "No hot water", "description": "Since Monday"}'
```
