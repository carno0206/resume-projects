# Spendwise — Django Expense Tracker
Python, Django, SQL, HTML and CSS. Supports registration/login/logout, per-user expense ownership, CRUD, category filtering, total and category spending bars, and CSV export. SQLite is the default for easy local setup; PostgreSQL is supported through environment variables.

```bash
python -m venv .venv
# Activate the virtual environment for your OS
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
python manage.py test
```
Open http://127.0.0.1:8000/, create an account and add expenses.

For PostgreSQL, create an empty database and set POSTGRES_DB, POSTGRES_USER, POSTGRES_PASSWORD, POSTGRES_HOST and POSTGRES_PORT in the environment before running migrate. Never commit credentials. Switching databases does not automatically copy existing records.

Migration 0002 retains any pre-upgrade expenses with no owner; they are hidden from all accounts. An administrator must explicitly assign verified ownership if migration of historical data is needed. No records are automatically assigned to the first registrant.

Local learning project; public deployment requires HTTPS, production settings, backups and further security review. Charts show category shares of the currently filtered results. CSV export includes all expenses belonging to the logged-in account.
