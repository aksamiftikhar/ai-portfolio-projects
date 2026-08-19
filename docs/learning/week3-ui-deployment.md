# Week 3 — Streamlit, Docker, Compose, and Service Readiness

## Purpose

Week 3 moves the repository from a backend-only engineering foundation toward
a small but realistic local application stack.

It introduces:

1. a Streamlit frontend consuming the FastAPI backend;
2. containerized runtime orchestration with Docker Compose and PostgreSQL.

## W3D1 — Streamlit Foundation

Implemented Streamlit fundamentals covering:

- application structure
- forms
- session/form state
- caching patterns

### Key lesson

Streamlit reruns application code as users interact with the interface, so
state must be handled explicitly. Cache only operations whose reuse semantics
are clear.

## W3D2 — Streamlit/FastAPI Integration

Connected the Streamlit frontend to the FastAPI backend.

Architectural boundary:

```text
Streamlit -> HTTP API -> application/service logic
```

The UI consumes backend capabilities rather than reimplementing backend
business rules.

## W3D3 — Reusable UI Components

Extracted repeated Streamlit presentation behavior into reusable components.

Reusable UI components belong to the presentation layer and should not become
a second business-logic layer.

## W3D4 — Docker Foundation

Added the Docker foundation for FastAPI.

Concepts established:

- application image
- build context
- container runtime command
- environment/configuration boundary
- host/container networking awareness

An image is a packaged runtime definition; a container is a running instance of
that image.

## W3D5 — Docker Compose Integration

Added a Compose stack containing FastAPI and PostgreSQL.

The database image is:

```text
postgres:17
```

The current local development values include:

```text
POSTGRES_USER=portfolio_user
POSTGRES_PASSWORD=portfolio_password
POSTGRES_DB=portfolio
```

These are development defaults, not production secret-management guidance.

### Persistence

PostgreSQL uses a named volume so its data survives ordinary container
recreation.

A deliberate reset may use:

```bash
docker compose down -v
```

only when removal of local development data is intended.

## Database Health and Readiness

PostgreSQL uses `pg_isready` as its health probe.

```text
container started != database ready
```

A database process can exist while PostgreSQL is still initializing. Readiness
checks let dependent services coordinate against actual service health.

## Compose Verification

```bash
docker compose config
docker compose up --build
docker compose ps
docker compose logs
docker compose down
```

Detached startup:

```bash
docker compose up --build -d
```

## Compose Smoke Tests

The repository includes:

```text
scripts/smoke_compose.sh
scripts/smoke_compose.py
```

Smoke tests validate the integrated runtime stack. They complement rather than
replace pytest.

## Week 3 Verification Checklist

```bash
git status --short
uv run python -m pytest -q
git diff --check
docker compose config
```

Then build/start the Compose stack and run the repository's Compose smoke-test
workflow.

## Architecture After Week 3

Logical source-code dependency:

```text
apps
  ↓
packages/modules
  ↓
packages/core
```

Runtime communication:

```text
User
  |
  v
Streamlit
  |
  v
FastAPI
  |
  v
PostgreSQL
```

The first diagram describes source-code dependencies; the second describes
runtime communication.

## Competencies Established

Week 3 demonstrates practice with:

- Streamlit state and caching
- frontend/backend separation
- API consumption from a Python UI
- reusable UI composition
- Docker image/container fundamentals
- Docker Compose orchestration
- PostgreSQL container configuration
- persistent Docker volumes
- health checks and readiness
- environment-driven service configuration
- integrated runtime smoke testing
