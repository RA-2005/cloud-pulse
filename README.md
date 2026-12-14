# CloudPulse

CloudPulse connects to an AWS account (read-only), scans it on a schedule, runs security and
cost rules, and shows a dashboard of findings by severity. An AI Advisor using RAG explains each
finding with cited fix steps.

> **Status:** In progress. Phase 0 (project setup) is done. See the roadmap below.

## Tech stack

| Layer | Choice |
|---|---|
| Backend | Python 3.11, FastAPI, SQLAlchemy 2.0 |
| Database | PostgreSQL 16 + pgvector (`pgvector/pgvector:pg16`) |
| Frontend | React 18, Vite, TypeScript |
| Containers | Docker Compose (db, backend, frontend) |

## Repository layout

```
backend/            FastAPI app (app/), tests, Dockerfile
frontend/           React + Vite + TypeScript app, Dockerfile
knowledge_base/     Markdown docs for the RAG advisor (Phase 5)
infra/terraform/    Deployment (stretch)
docker-compose.yml  Local stack: db + backend + frontend
.env.example        Template for your local .env (never commit .env)
```

## Run it with Docker (recommended)

Prerequisites: Docker Desktop running.

```powershell
# 1. Create your local env file (PowerShell). On macOS/Linux: cp .env.example .env
Copy-Item .env.example .env

# 2. Build and start db, backend and frontend
docker compose up --build
```

Then check:

| What | Where | Expected |
|---|---|---|
| Frontend | http://localhost:5173 | Page says **API healthy** and **Database: ok** |
| Backend health | http://localhost:8000/health | `{"status":"ok","database":"ok"}` |
| API docs | http://localhost:8000/docs | Swagger UI |

Stop with `Ctrl+C`, then `docker compose down`. Add `-v` to also delete the database volume.
After changing code, run `docker compose up --build` again.

## Run without Docker (for development)

Backend (needs a Postgres; easiest is `docker compose up db`):

```powershell
cd backend
py -3.11 -m venv .venv
.venv\Scripts\activate
pip install -r requirements-dev.txt
$env:DATABASE_URL = "postgresql+psycopg://cloudpulse:change-me@localhost:5432/cloudpulse"
uvicorn app.main:app --reload
```

Frontend (Node 20.19+ or 22 LTS):

```powershell
cd frontend
npm install
npm run dev          # http://localhost:5173, proxies /api to http://localhost:8000
```

## Tests and lint

```powershell
cd backend;  ruff check .;  pytest
cd frontend; npm run lint;  npm test;  npm run build
```

## Roadmap

- [x] Phase 0: project setup, `/health`, Docker Compose
- [ ] Phase 1: database models, migrations, JWT auth
- [ ] Phase 2: AWS accounts, scanner, rules engine
- [ ] Phase 3: dashboard API and frontend
- [ ] Phase 4: scheduled scans
- [ ] Phase 5: RAG AI Advisor
- [ ] Phase 6: CI/CD, coverage, full README
