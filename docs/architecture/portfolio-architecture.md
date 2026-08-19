# Portfolio Architecture

## Objective

Build multiple AI applications on a shared, production-oriented engineering
platform.

The repository separates executable applications, reusable application
capabilities, shared technical infrastructure, tests, evaluations, sample
data, UI concerns, and deployment configuration.

By the end of Week 3 the engineering platform includes a FastAPI backend,
Streamlit frontend patterns, containerization, and a Docker Compose development
stack with PostgreSQL.

## Repository Layers

### Applications: `apps/`

The `apps/` directory contains client-facing application entry points.

Current portfolio application areas include:

- Knowledge Assistant
- Data Copilot
- Web-to-Content AI
- Business Assistants
- Image Search Engine
- Multi-Agent System

Application entry points may call reusable capabilities from
`packages/modules/`.

Route and UI code should coordinate requests and presentation rather than
contain reusable business logic.

### API Layer

The FastAPI application handles transport concerns such as:

- HTTP routing
- request parsing
- Pydantic validation
- response serialization
- API error mapping
- dependency wiring
- upload/download transport behavior

API routes should delegate reusable work to services/modules.

### Streamlit UI Layer

Week 3 introduces Streamlit as the initial interactive frontend.

Its responsibilities include:

- collecting user input
- managing UI/session state
- displaying API results
- applying caching where appropriate
- composing reusable UI components

Streamlit should consume backend capabilities through the API rather than
duplicate backend business rules.

### Application Modules: `packages/modules/`

This package contains reusable application/business logic such as:

- content generation
- document retrieval
- data analysis
- resume screening
- web extraction
- image search

Modules may use `packages/core/` but must not depend on UI frameworks or
FastAPI route definitions.

### Core: `packages/core/`

Shared technical facilities include:

- typed configuration
- structured logging
- shared exception classes
- external-service utilities
- common interfaces/helpers

Core must remain independent of individual applications and application
modules.

### Evaluation Utilities: `packages/evaluation/`

Contains reusable code for evaluating application and AI-system quality.

### Observability: `packages/observability/`

Contains shared tracing, monitoring, metrics, latency, and usage facilities.

### Tests: `tests/`

Contains automated software tests. Week 2 established API-testing patterns
including pytest fixtures, mocks, dependency overrides, and error-contract
assertions.

Run tests with:

```bash
uv run python -m pytest -q
```

### Evaluation Cases: `evals/`

Contains evaluation datasets, cases, expected outputs, rubrics, and
configurations. Reusable evaluation code belongs in `packages/evaluation/`.

### Sample Data: `sample_data/`

Contains small, safe, non-confidential files for development, tests, demos, and
portfolio examples.

Secrets, private client data, and large production datasets must not be stored
here.

### Infrastructure

Deployment/environment configuration is kept separate from reusable
application logic.

Week 3 adds:

1. Docker containerization for reproducible application execution.
2. Docker Compose for local multi-service orchestration.

The Compose stack includes:

- FastAPI API service
- PostgreSQL 17
- persistent PostgreSQL named volume
- PostgreSQL health check
- API startup coordination based on database readiness

Runtime orchestration does not redefine source-code dependency rules.

### Scripts: `scripts/`

Contains utility, demonstration, setup, maintenance, and smoke-test programs.

Week 3 adds:

```text
scripts/smoke_compose.sh
scripts/smoke_compose.py
```

## Source-Code Dependency Direction

```text
apps/
  |
  v
packages/modules/
  |
  v
packages/core/
```

Rules:

1. Applications may call application modules.
2. Application modules may use core facilities.
3. Core must not import applications or application modules.
4. UI code should not contain the main application logic.
5. API routes should delegate reusable work.
6. Streamlit should consume backend capabilities instead of duplicating them.
7. Tests may import the code they test.

## Runtime Deployment View

Week 3 adds a separate runtime topology:

```text
Browser
  |
  v
Streamlit UI
  |
  | HTTP
  v
FastAPI API
  |
  v
PostgreSQL
```

Compose manages service creation, networking, configuration, persistence, and
readiness relationships.

A runtime dependency such as:

```text
API -> healthy database
```

does not imply that API route modules should contain database-infrastructure
logic.

## Request Flow

```text
User
  |
  v
Streamlit UI
  |
  v
FastAPI route
  |
  v
Application service/module
  |
  v
Core facilities / external services / data storage
```

## Configuration Boundaries

Configuration should be explicit and environment-driven.

Committed examples such as `.env.example` document expected settings. Local
secrets and machine-specific values belong in an uncommitted `.env`.

Containerized services should receive configuration through environment/Compose
settings rather than hard-coded machine assumptions.

## Health and Readiness

Week 3 distinguishes:

- **started**: the runtime launched the process/container;
- **ready**: the service is initialized enough to accept useful work.

These states are not equivalent.

PostgreSQL therefore uses a `pg_isready` health check. Dependent services can
coordinate against database health instead of assuming container creation means
database availability.

## Testing Strategy

The repository uses complementary verification layers.

### Unit and API tests

```bash
uv run python -m pytest -q
```

### Compose configuration validation

```bash
docker compose config
```

### Runtime smoke tests

Use the Week 3 Compose smoke-test scripts to verify the assembled services work
together.

Unit tests do not prove that a containerized multi-service runtime is healthy;
a smoke test does not replace focused unit/API tests.

## Architecture Principles

1. Keep executable application entry points inside `apps/`.
2. Keep reusable application logic inside `packages/modules/`.
3. Keep shared technical facilities inside `packages/core/`.
4. Keep secrets outside source control.
5. Use typed configuration and structured logging.
6. Add automated tests for major capabilities.
7. Keep software tests separate from AI-quality evaluation cases.
8. Keep UI concerns separate from backend/domain logic.
9. Use stable API validation and error contracts.
10. Prefer dependency injection over hidden service construction.
11. Use async execution intentionally.
12. Containerize runtime services without coupling business logic to Docker.
13. Distinguish service readiness from process startup.
14. Use persistent volumes only where state should survive recreation.
15. Use smoke tests to verify integrated runtime behavior.
16. Document architectural decisions and trade-offs.
17. Build and verify locally before introducing cloud infrastructure.
18. Prefer simple implementations before adding frameworks.
