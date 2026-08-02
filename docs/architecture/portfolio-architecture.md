# Portfolio Architecture

## Objective

Build multiple AI applications on a shared, production-oriented engineering
platform.

The repository separates executable applications, reusable application
capabilities, shared technical infrastructure, tests, evaluations, and sample
data.

## Repository Layers

### Applications: `apps/`

The `apps/` directory contains client-facing portfolio applications.

Current application areas include:

- Knowledge Assistant
- Data Copilot
- Web-to-Content AI
- Business Assistants
- Image Search Engine
- Multi-Agent System

Each application may eventually contain its own API and user interface.

Application entry points may call reusable capabilities from
`packages/modules/`.

### Application Modules: `packages/modules/`

This package contains reusable application and business logic.

Examples include:

- content generation;
- document retrieval;
- data analysis;
- resume screening;
- web extraction;
- image search.

Application modules may use shared facilities from `packages/core/`.

Application modules must not depend on UI frameworks or FastAPI route
definitions.

### Core: `packages/core/`

This package contains shared technical facilities, including:

- typed configuration;
- structured logging;
- shared exception classes;
- external-service utilities;
- common interfaces and helpers.

The core package must remain independent of individual applications and
application modules.

### Evaluation Utilities: `packages/evaluation/`

This package contains reusable Python code for evaluating application and
AI-system quality.

Examples include metrics, evaluation helpers, experiment utilities, and
regression-comparison logic.

### Observability: `packages/observability/`

This package contains shared facilities for:

- tracing;
- monitoring;
- metrics;
- latency measurement;
- token and usage tracking.

### Tests: `tests/`

This directory contains automated software tests.

Its structure should mirror the code being tested.

Examples:

- `packages/core/` is tested by `tests/core/`;
- `packages/modules/` is tested by `tests/modules/`.

### Evaluation Cases: `evals/`

This directory contains evaluation datasets, test cases, expected outputs,
rubrics, and evaluation configurations.

Reusable evaluation code belongs in `packages/evaluation/`, while concrete
evaluation cases belong in `evals/`.

### Sample Data: `sample_data/`

This directory contains small, safe, non-confidential files used for
development, tests, demonstrations, and portfolio examples.

Secrets, private client data, and large production datasets must not be stored
here.

### Infrastructure: `infrastructure/`

This directory contains deployment and environment configuration, such as
Docker files, database initialization, continuous integration, and deployment
configuration.

### Scripts: `scripts/`

This directory contains focused utility, demonstration, setup, and maintenance
programs.

## Dependency Direction

The intended dependency flow is:

    apps/
      |
      v
    packages/modules/
      |
      v
    packages/core/

The arrows mean that a higher layer may use the layer below it.

The dependency rules are:

1. Applications may call application modules.
2. Application modules may use core facilities.
3. Core must not import applications or application modules.
4. User-interface code should not contain the main application logic.
5. API routes should delegate application work to modules.
6. Tests may import the code they are testing.

## Example Request Flow

A future request may travel through the system as follows:

    User
      |
      v
    User interface
      |
      v
    API
      |
      v
    Application module
      |
      v
    Core facilities, external services, or data storage

The result travels back through the layers to the user.

## Architecture Principles

1. Keep executable application entry points inside `apps/`.
2. Keep reusable application logic inside `packages/modules/`.
3. Keep shared technical facilities inside `packages/core/`.
4. Keep secrets outside source control.
5. Use typed configuration and structured logging.
6. Add automated tests for every major capability.
7. Keep software tests separate from AI-quality evaluation cases.
8. Document architectural decisions and trade-offs.
9. Build locally before introducing cloud infrastructure.
10. Prefer simple implementations before adding frameworks.
