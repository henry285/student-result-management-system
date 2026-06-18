Online Student Result Management System (Django)

Quick start (local SQLite)

1. Create virtualenv and install:

```bash
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```

2. Copy environment example and edit as needed:

```bash
copy .env.example .env
```

3. Run migrations and start server:

```bash
python manage.py migrate
python manage.py runserver
```

4. Create superuser:

```bash
python manage.py createsuperuser
```

Cloud storage

- The project supports AWS S3 via `django-storages`. Set `USE_S3=1` and provide AWS credentials in environment variables as shown in `.env.example`.

Notes

- Templates and static assets are provided with a light/dark theme toggle saved to `localStorage`.
- Password reset uses the console backend by default; configure email settings in production.
