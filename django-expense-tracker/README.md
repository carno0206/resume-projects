# Spendwise — Django Expense Tracker
A responsive single-user expense management learning project using Python, Django, SQL (SQLite), HTML and CSS.

## Features
- Add, view, edit and delete expenses (CRUD).
- Filter transactions by category and view spending totals.
- Store records in SQLite using the Django ORM; validate positive amounts.
- CSRF-protected create, update and delete forms.

## Run locally on Windows
Install Python 3.10+ (3.12 recommended). Open a terminal in this folder:

```powershell
py -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe manage.py migrate
.venv\Scripts\python.exe manage.py runserver
```

Open http://127.0.0.1:8000/ in a browser. Start by adding an expense, then edit, filter or delete it. On macOS/Linux, use `python3 -m venv .venv` and `.venv/bin/python` instead.

Run the included automated tests: `.venv\Scripts\python.exe manage.py test` (or `.venv/bin/python manage.py test`).

## How it works
Browser form → URL routing → Django view → ModelForm validation → ORM → SQLite. The dashboard uses SQL aggregation via the ORM (`Sum`) and renders a Django template.

## Interview preparation
Understand the Model-View-Template pattern, CRUD, form validation, migrations, CSRF, query filtering and aggregation. Explain these using the actual source code and run the project before presenting it.

## Scope
Local single-user demo. No authentication, per-user isolation or production hosting is implemented; do not deploy it publicly with personal data. Dependencies must be installed to run the app and tests.
