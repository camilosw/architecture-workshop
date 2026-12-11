# Step 5 – HTML forms and CRUD

Goal: let tenants **report** incidents with a form, and let agents **see,
update and delete** them. CRUD = **C**reate, **R**ead, **U**pdate, **D**elete.

## Pages

| Method | URL | What it does |
|--------|-----|--------------|
| GET | `/` | List of incidents |
| GET | `/incidents/new` | Tenant form |
| POST | `/incidents` | Receives the form, creates the incident, redirects to the detail |
| GET | `/incidents/{id}` | Detail of one incident |
| POST | `/incidents/{id}/status` | Agent changes the status (simulated email) |
| GET | `/incidents/{id}/delete` | "Are you sure?" page |
| POST | `/incidents/{id}/delete` | Deletes and redirects to the list |

## Key ideas

- **`Form(...)`**: FastAPI reads the fields of the HTML form (`name="title"` → `title: str = Form(...)`).
- **Post/Redirect/Get**: after a successful POST we answer with a *redirect*
  (status 303) to a normal page. If the user presses F5, the form is not sent twice.
- **Validation lives in the service** (`app/services/incidents.py`): the title
  must have 5+ characters, etc. The service raises a `ValueError`; the route
  catches it and shows the form again with the error **and what the user typed**.
- HTML forms only know GET and POST, so update and delete use POST.
  (In step 6, with an API, we will use PUT and DELETE.)

## What changed since step 4

- `app/repositories/incidents.py`: `get_by_id`, `update`, `delete`.
- `app/services/incidents.py`: validation, `change_status` (+ email), `delete_incident`.
- `app/routes/incidents.py`: the new pages.
- `app/templates/`: `incident_form.html`, `incident_detail.html`, `incident_confirm_delete.html`.

The database did not change, so there are no new migrations.

## Run it

PostgreSQL must be running (`docker compose up -d` at the root of the repo, or a Neon database in `.env`: see the root README).

```bash
cd step-05-forms-crud
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
alembic upgrade head
uvicorn app.main:app --reload
```

Try it: report an incident with a 2-letter title (you'll see the error),
then a valid one, change its status (look at the terminal for the email),
and delete it.
