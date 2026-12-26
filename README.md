# TRAST

Travel assistant for Dar es Salaam: a web app (PWA) and an Android app from the same code.

## Run it

    python -m venv .venv
    source .venv/bin/activate          # Windows: .venv\Scripts\activate
    pip install -r backend/requirements.txt
    cd backend
    flask --app wsgi run --debug

Open http://127.0.0.1:5000. Run tests from `backend/` with `pytest`.

The database is not connected yet; that is a Phase 1 task.

## Folders

| Folder | Content | Lead |
| --- | --- | --- |
| backend/ | Flask app: routes, models, services, tests | Kijuba |
| frontend/ | Web pages, styles, scripts | Ammar |
| mobile/ | Android wrapper | Ammar |
| data/ | Stops, routes, fares | Deogratius |
| docs/ | Decisions and API notes | Deogratius |

Team rules: see CONTRIBUTING.md.
