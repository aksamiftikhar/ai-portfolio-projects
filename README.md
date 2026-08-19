# AI Portfolio Projects

A production-oriented AI engineering portfolio built as a modular monorepo.

The repository is developed incrementally as an applied AI engineering learning
and portfolio platform. The implementation through Week 3 covers project
structure, configuration, logging, FastAPI application engineering, automated
testing, Streamlit UI integration, Docker, Docker Compose, PostgreSQL service
orchestration, and readiness checks.

## Portfolio Applications

1. Knowledge Assistant
2. Data Copilot
3. Web-to-Content AI
4. Business Assistants
5. Image Search Engine
6. Multi-Agent System

## Progress Through Week 3

### Week 1 — Engineering Foundation

Completed:

- Python 3.12 project managed with `uv`
- Git feature-branch workflow
- typed environment-based configuration
- structured logging
- shared exception handling
- layered monorepo architecture
- configuration/logging demonstration scripts
- automated foundation tests

Week 1 is tagged as `week-1-foundation`.

### Week 2 — FastAPI Application Engineering

Completed:

- FastAPI application foundation
- `/health` and `/info` endpoints
- typed Pydantic request/response models
- validation and stable API error contracts
- dependency injection
- async/concurrent service examples
- file upload validation and result downloads
- pytest fixtures, mocks, and dependency overrides
- independent API engineering gate

Week 2 is tagged as `week-2-engineering-foundation`.

### Week 3 — UI and Deployment Foundation

Completed implementation:

- Streamlit form/state/caching foundation
- Streamlit-to-FastAPI integration
- reusable Streamlit UI components
- Docker foundation for FastAPI
- Docker Compose stack
- PostgreSQL 17 service
- persistent PostgreSQL volume
- database health/readiness checks
- API startup coordination with database readiness
- shell and Python Compose smoke-test tooling

## Repository Structure

* `apps/`: client-facing applications and executable entry points
* `packages/modules/`: reusable application and business capabilities
* `packages/core/`: shared configuration and technical utilities
* `packages/evaluation/`: model and application evaluation
* `packages/observability/`: logging, tracing, and monitoring
* `tests/`: automated tests
* `docs/`: architecture and learning documentation
* `evals/`: evaluation cases and rubrics
* `sample_data/`: safe development/demo data
* `infrastructure/`: deployment and infrastructure configuration
* `scripts/`: utility, demonstration, and smoke-test programs

## Prerequisites

The current development environment uses:

* WSL 2
* VS Code with the WSL extension
* Python 3.12
* uv
* Git
* Docker with Compose support

Verify the tools:

```bash
python3 --version
uv --version
git --version
docker --version
docker compose version
```

## Clone and Install

```bash
git clone https://github.com/aksamiftikhar/ai-portfolio-projects.git
cd ai-portfolio-projects
uv sync
```

## Configure the Environment

Create a local `.env` from the committed example:

```bash
cp .env.example .env
```

Do not commit `.env`; it may contain secrets or machine-specific values.

## Run the Test Suite

Always run pytest as a Python module:

```bash
uv run python -m pytest -q
```

## Week 1 Demonstrations

```bash
uv run python -m scripts.config_demo
uv run python -m scripts.logging_demo
uv run python -m scripts.exception_demo
```

The exception demo intentionally generates and logs a controlled application
error.

## Docker Compose Development Stack

Week 3 introduces a local multi-service stack containing the FastAPI API and
PostgreSQL.

Validate Compose configuration:

```bash
docker compose config
```

Build and start:

```bash
docker compose up --build
```

Or run detached:

```bash
docker compose up --build -d
```

Inspect services and logs:

```bash
docker compose ps
docker compose logs
```

Stop the stack:

```bash
docker compose down
```

To deliberately remove the development database volume as well:

```bash
docker compose down -v
```

The database health check distinguishes a container that has started from a
PostgreSQL service that is actually ready to accept connections.

## Compose Smoke Tests

Week 3 includes:

```text
scripts/smoke_compose.sh
scripts/smoke_compose.py
```

These validate the integrated Compose runtime and complement the pytest suite.

## Development Verification

Before committing:

```bash
git status --short
uv run python -m pytest -q
git diff --check
```

For deployment-related changes also run:

```bash
docker compose config
```

and the relevant Compose smoke test.

## Architecture

Logical source-code dependency direction:

```text
apps
  ↓
packages/modules
  ↓
packages/core
```

Week 3 adds a separate runtime view:

```text
Streamlit
  ↓ HTTP
FastAPI
  ↓
PostgreSQL
```

Runtime service dependencies do not change the source-code layering rules.

See:

```text
docs/architecture/portfolio-architecture.md
docs/learning/week3-ui-deployment.md
```
