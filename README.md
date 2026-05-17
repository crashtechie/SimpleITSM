# SimpleITSM

SimpleITSM is an IT service management project with a Django-based backend and
supporting frontend and docs folders.

## Current Stack

- Backend: Django (Python)
- Database: PostgreSQL
- Local orchestration: Docker Compose

## Project Structure

- `backend/`: Django application and API services
- `frontend/`: Frontend application (UI)
- `docs/`: Project documentation
- `docker-compose.yml`: Container orchestration for local environments

## Getting Started

Backend setup and runtime instructions are documented in
`backend/README.md`.

## Quick Start With Docker Compose

From the repository root:

```bash
docker compose up --build -d
```

The backend is exposed on `http://localhost:8000`.

Health endpoint:

- `GET /api/health/` returns `{"status": "ok"}`

Quick verification:

```bash
curl http://localhost:8000/api/health/
```

## License

This project is licensed under the MIT License. See `LICENSE` for details.
