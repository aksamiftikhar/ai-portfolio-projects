# AI Portfolio Projects

A production-oriented AI engineering portfolio built as a modular monorepo.

## Portfolio Applications

1. Knowledge Assistant
2. Data Copilot
3. Web-to-Content AI
4. Business Assistants
5. Image Search Engine
6. Multi-Agent System

## Repository Structure

* `apps/`: client-facing portfolio applications
* `packages/modules/`: reusable application and business capabilities
* `packages/core/`: shared configuration and technical utilities
* `packages/evaluation/`: model and application evaluation
* `packages/observability/`: logging, tracing, and monitoring
* `tests/`: automated tests
* `docs/`: architecture and learning documentation
* `data/`: local sample and development data
* `infrastructure/`: deployment and infrastructure configuration

## Prerequisites

The development environment currently uses:

* WSL 2
* VS Code with the WSL extension
* Python 3.12
* uv
* Git

Verify that the required tools are available:

```bash
python3 --version
uv --version
git --version
```

## Clone the Repository

```bash
git clone https://github.com/aksamiftikhar/ai-portfolio-projects.git
cd ai-portfolio-projects
```

## Install Dependencies

Synchronize the virtual environment and install the dependencies recorded in `uv.lock`:

```bash
uv sync
```

`uv` automatically creates the project virtual environment when required.

## Configure the Environment

Create a local `.env` file from the committed example:

```bash
cp .env.example .env
```

The default development values can be used for the current learning exercises.

Do not commit `.env` because it may later contain secrets or machine-specific configuration.

## Run the Test Suite

```bash
uv run python -m pytest -q
```

A successful setup should report all tests as passing.

## Verify the Configuration Demo

```bash
uv run python -m scripts.config_demo
```

## Verify Structured Logging

```bash
uv run python -m scripts.logging_demo
```

## Verify Error Handling

```bash
uv run python -m scripts.exception_demo
```

The exception demonstration intentionally generates and logs a controlled application error.

## Development Commands

Check the working tree:

```bash
git status --short
```

Run the complete test suite:

```bash
uv run python -m pytest -q
```

Check changes for whitespace errors:

```bash
git diff --check
```

## Architecture

The repository follows a layered dependency direction:

```text
apps
  ↓
packages/modules
  ↓
packages/core and technical infrastructure
```

Applications may use reusable modules, and modules may use shared technical facilities. Shared lower-level packages must not depend on application entry points.

See the detailed architecture documentation:

```text
docs/architecture/portfolio-architecture.md
```
