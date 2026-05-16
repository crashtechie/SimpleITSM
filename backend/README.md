# Backend Setup

This backend is configured as a Django API intended to run behind Nginx, with a separate React frontend.

## 1. Environment Variables

Copy the template and fill in secure values:

```bash
cp backend/.env.example .env
```

The Django settings load `.env` from the project root.

## 2. Install Dependencies

From the backend directory:

```bash
uv sync
```

## 3. Run Migrations and Collect Static Files

```bash
uv run python manage.py migrate
uv run python manage.py collectstatic --noinput
```

## 4. Local Development Server

```bash
uv run python manage.py runserver 0.0.0.0:8000
```

## 5. Production (Gunicorn)

```bash
uv run gunicorn config.wsgi:application -c gunicorn.conf.py
```

Nginx should reverse proxy requests to the Gunicorn service and serve static assets from `backend/staticfiles` after `collectstatic`.
