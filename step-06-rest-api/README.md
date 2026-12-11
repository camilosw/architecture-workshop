# Step 6 – From HTML to a REST API

Goal: offer the same functionality as **JSON**, so that other programs (a
React app, a mobile app...) can use it.

## The key lesson

```
                 ┌── routes/incidents.py      (HTML, step 5)  ──┐
Browser / React ─┤                                              ├─> services/ ─> repositories/ ─> DB
                 └── routes/api_incidents.py  (JSON, NEW)     ──┘
```

**Only the routes layer changed.** `services/` and `repositories/` are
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
- `app/routes/api_incidents.py`: the API routes.
- `app/main.py`: registers the API and enables **CORS** for the React app (step 7).

## Run it

PostgreSQL must be running (`docker compose up -d` at the root of the repo, or a Neon database in `.env`: see the root README).

```bash
cd step-06-rest-api
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
alembic upgrade head
uvicorn app.main:app --reload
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
