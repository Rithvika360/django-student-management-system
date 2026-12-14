# StudentHub — Django Student Management System

A responsive student/course administration portfolio project built with Django 6.1, Python 3.13+, SQLite and Bootstrap 5.

## Features

- Account registration, login/logout, Django password validators and protected views.
- Dashboard with student/course/active-student statistics and recent students.
- Student CRUD, search, pagination, course assignment and validation.
- Course CRUD and student relationship management.
- Django admin with searchable, filterable model configurations.
- Responsive Bootstrap UI, custom CSS, messages and secure POST-based deletion.
- Environment-driven deployment settings and WhiteNoise static-file serving.

## Requirements

- Python 3.13+
- pip
- Git (optional)

## Local installation

### Windows PowerShell

```powershell
py -3.13 -m venv .venv
.venv\\Scripts\\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
python manage.py check
python manage.py makemigrations students
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

### macOS / Linux

```bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
cp .env.example .env
python manage.py check
python manage.py makemigrations students
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/. Register a normal account or use the superuser at `/admin/`.

## Environment variables

Copy `.env.example` to `.env`. Django does not load `.env` automatically in this minimal project; export variables in your shell or configure them in your hosting provider.

- `SECRET_KEY`: use a unique random secret in production.
- `DEBUG`: set to `False` in production.
- `ALLOWED_HOSTS`: comma-separated hostnames.
- `CSRF_TRUSTED_ORIGINS`: comma-separated full origins, including `https://`.

Example secret generation:

```bash
python -c "import secrets; print(secrets.token_urlsafe(50))"
```

## GitHub repository structure

```text
student_management_system/
├── config/
├── students/
│   └── migrations/
├── static/css/
├── templates/
├── .env.example
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md
```

Commit generated migration files after running `makemigrations`. Never commit `.env`, `db.sqlite3`, virtual environments or `staticfiles/`.

## Deploy to Render

1. Push the project to GitHub.
2. Create a new **Web Service** on Render and connect the repository.
3. Choose a Python runtime compatible with Python 3.13+.
4. Build command: `pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate`
5. Start command: `gunicorn config.wsgi:application`
6. Add environment variables: `SECRET_KEY` (strong random value), `DEBUG=False`, `ALLOWED_HOSTS=your-service.onrender.com`, and `CSRF_TRUSTED_ORIGINS=https://your-service.onrender.com`.
7. Add a persistent disk and place SQLite database on it only if you deliberately configure `DATABASES` to use that mounted path. Without persistent storage, SQLite data may be lost on redeploy/restart. For a serious production deployment, use Render PostgreSQL and switch the database engine/configuration accordingly.
8. Run `python manage.py createsuperuser` through the provider's shell after deployment.

## Deploy to PythonAnywhere

1. Push the project to GitHub and clone it in a PythonAnywhere Bash console.
2. Create a Python 3.13 virtual environment and install `requirements.txt`.
3. Run `python manage.py migrate`, `python manage.py collectstatic --noinput`, and `python manage.py createsuperuser`.
4. In the **Web** tab, create a manual-config web app using Python 3.13.
5. Set the virtualenv path to your project `.venv`.
6. Set the WSGI configuration file to import `application` from `config.wsgi`.
7. Set working directory to the project root.
8. Configure environment variables in the WSGI file or console: `SECRET_KEY`, `DEBUG=False`, and `ALLOWED_HOSTS=yourusername.pythonanywhere.com`; add the HTTPS origin to `CSRF_TRUSTED_ORIGINS`.
9. Set the static files mapping URL `/static/` to the `staticfiles` directory (or use WhiteNoise as configured), then reload the web app.

## Production notes

This is a complete runnable portfolio starter, but a single SQLite file is not a robust multi-instance production database. Back up the database, use HTTPS, set a private secret, keep dependencies patched, and prefer managed PostgreSQL for production workloads. Configure a persistent disk if deploying SQLite to a host with ephemeral filesystems. `runserver` is for development only.
