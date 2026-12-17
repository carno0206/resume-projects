# Spendwise — Django & MongoDB Expense Tracker

A Django 5.2 application using the official Django MongoDB Backend (PyMongo). MongoDB is the only configured database for expenses, authentication and sessions. Features: register/login/logout, private expense CRUD, category filters, spending totals and charts, CSV export, and positive amount validation in forms. MongoDB document IDs use ObjectId.

## Setup

Install Python 3.10+ and run MongoDB Community Server locally, or create a MongoDB Atlas cluster with a database user and permitted network access. Use MongoDB 7.0 or newer. In this folder:

```bash
python -m venv .venv
# Activate the virtual environment for your OS.
pip install -r requirements.txt
# Optional: set MONGODB_URI and MONGODB_DATABASE in your environment.
python manage.py makemigrations contenttypes auth expenses
python manage.py migrate
python manage.py runserver
```

The first makemigrations command generates ObjectId-compatible migrations in mongo_migrations/. It is required on a fresh checkout; preserve generated migrations for subsequent runs. The original SQL migrations remain in the repository for historical reference but are not used by this configuration.

Default database: spendwise at mongodb://127.0.0.1:27017/. For Atlas, set MONGODB_URI to the connection string and MONGODB_DATABASE to the desired database name. Do not commit credentials. In PowerShell use $env:MONGODB_URI = 'your-connection-string'; on macOS/Linux use export MONGODB_URI='your-connection-string'.

Open http://127.0.0.1:8000/, register, and create expenses. Run `python manage.py test` with access to a separate development MongoDB instance where the test runner can create and drop its test database. Do not run tests against production.

## Database change
The previous SQLite/PostgreSQL setup is replaced by MongoDB, not an SQL fallback. Existing relational records are not automatically copied. Preserve your old database separately if you have historical data. MongoDB stores BSON documents in collections; the Django ORM issues queries through the backend driver. Monetary amounts use DecimalField and the form validates positive values; the old SQL CHECK constraint is no longer used. Direct database writes must enforce validation separately.

This is a local learning project. Hosting, backups, database access controls, HTTPS and further testing are needed before production use. The code requires a running MongoDB service; no database or credentials are bundled.

Official setup reference: https://django-mongodb-backend.readthedocs.io/en/5.2.x/intro/configure/
