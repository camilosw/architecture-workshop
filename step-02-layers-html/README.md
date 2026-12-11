# Step 2 – A backend in 3 layers (rendering HTML)

Goal: understand how a backend is organized in **layers**, each with one job.

```
Browser ──HTTP──> controllers/ ──> services/        ──> repositories/     ──> data
                  (HTTP + HTML)     (business rules)     (save / read data)
```

| Layer | Standard name | Folder | Job | Knows about |
|-------|---------------|--------|-----|-------------|
| Controllers (+ templates) | **Presentation layer** | `app/controllers/`, `app/templates/` | Receive the request, call the service, build the response (HTML here, JSON from step 6) | HTTP, templates |
| Services | **Business logic layer** | `app/services/` | Business rules ("new incidents start as *received*", "send an email") | Nothing about HTTP or databases |
| Repositories | **Data access layer** | `app/repositories/` | Save and read data | Where the data lives |

**Golden rule:** each layer only talks to the layer right below it.

**Controller vs route.** A *route* is just a method + URL, like `GET /`.
In FastAPI the decorator `@router.get("/")` connects that route to the
*controller* function written right below it. The controller is the code
that does the work: call the service and build the response.

In this step the data lives in a Python list (memory). It disappears when
the server restarts. That is on purpose: in step 3 we swap it for PostgreSQL
and **only the repository changes**.

## Run it

```bash
cd step-02-layers-html
uv sync                          # first time: installs Python 3.12 and the libraries
uv run uvicorn app.main:app --reload
```

Open http://localhost:8000. Look at the terminal: you will see the
"simulated emails" printed by the service layer.

## Things to look at

1. `app/controllers/incidents.py` – the controller asks the service for the incidents and renders a template.
2. `app/services/incidents.py` – `create_incident` sets the status to `"received"` and sends the email. That is a *business rule*.
3. `app/repositories/incidents.py` – the only place that knows the data is a list.
