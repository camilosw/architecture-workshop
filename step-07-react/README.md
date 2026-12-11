# Step 7 – A React frontend

Goal: build the user interface as a separate app (React) that talks to our
REST API from step 6.

```
frontend/ (React, http://localhost:5173)  ──fetch JSON──>  backend/ (FastAPI, http://localhost:8000)
```

`backend/` is **the same code as step 6** (only the database name changed).
All the new code is in `frontend/`.

## Components

```
App                    loads the incidents (useEffect + fetch), loading / error states
├── IncidentForm       controlled form, POST JSON to /api/incidents
└── IncidentList       receives the list and draws one card per incident
    └── IncidentCard   shows one incident
```

Files: `frontend/src/App.jsx` and `frontend/src/components/`.

## Key ideas

- **Component**: a function that returns what to draw (JSX, looks like HTML).
- **Props**: data a parent gives to a child (`<IncidentCard incident={...} />`).
- **`useState`**: data that, when it changes, makes React draw again.
- **`useEffect(..., [])`**: run something once when the component appears (here: load the data).
- **`fetch`**: call the API. `await response.json()` turns the answer into JavaScript objects.
- **Controlled form**: each input's value comes from the state, and `onChange` updates it.
- **Loading and error states**: the network is slow and can fail; the UI must say so.
- If the backend refuses the data (e.g. short title), the error message written
  in the **service layer** is shown in React. The rule lives in one place only.

## Run it (two terminals)

PostgreSQL must be running (`docker compose up -d` at the root of the repo, or a Neon database in `.env`: see the root README).

Terminal 1 – backend:

```bash
cd step-07-react/backend
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
alembic upgrade head
uvicorn app.main:app --reload
```

Terminal 2 – frontend (needs Node.js 20+):

```bash
cd step-07-react/frontend
npm install
npm run dev
```

Open http://localhost:5173.

> The frontend skeleton was created with `npm create vite@latest frontend -- --template react`
> and then cleaned up.
