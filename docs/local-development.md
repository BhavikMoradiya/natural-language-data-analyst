# Local Development

## Prerequisites

Install these before running the project locally:

- Python 3.11+
- Git
- `make`
- Internet access for first-time dependency installation

Optional tools:

- Docker Desktop or another Docker-compatible runtime
- Terraform 1.6+
- AWS CLI v2
- Ollama or vLLM for private/local model experiments

## First Run

```bash
make validate
```

This command creates `.venv`, installs development dependencies, runs linting, runs static typing, and executes tests.

Equivalent manual commands:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
ruff check .
mypy src
pytest
```

## Run the API

```bash
source .venv/bin/activate
uvicorn natural_language_data_analyst.api:app --reload
```

Endpoints:

```bash
curl http://127.0.0.1:8000/healthz
curl http://127.0.0.1:8000/readiness
```

## Docker

```bash
docker compose up --build
```

Docker is optional for the current scaffold. Later implementation phases may add PostgreSQL, Redis, OpenSearch, Neo4j, or local model services.

## Configuration

Copy `.env.example` to `.env` only when you need local overrides.

```bash
cp .env.example .env
```

Do not commit `.env`.

Default local behavior uses:

- `APP_ENVIRONMENT=local`
- `APP_DEFAULT_MODEL_PROVIDER=mock`
- `APP_AWS_REGION=us-east-1`

## Provider Credentials

No provider credentials are required for scaffold validation.

When real providers are implemented, configure credentials through environment variables or managed secret stores. Never hardcode keys in source, tests, docs, Docker images, or Terraform state.

## Local Validation Checklist

- `make validate` succeeds.
- `/healthz` returns `{"status":"ok","service":"natural-language-data-analyst"}`.
- `/readiness` describes implemented scope honestly.
- No benchmark numbers are published unless generated from a reproducible run.
- No secrets are present in Git history or working tree.

## Troubleshooting

- If dependency installation fails, verify Python 3.11+ and network access.
- If `mypy` fails after adding integrations, type provider boundaries instead of suppressing errors broadly.
- If Docker ports conflict, change the host port in `docker-compose.yml`.
- If cloud commands are added later, run them against a sandbox AWS account first.
