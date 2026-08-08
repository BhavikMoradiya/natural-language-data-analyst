#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

python3 - <<'PY'
import sys
if sys.version_info < (3, 11):
    raise SystemExit("Python 3.11 or newer is required")
print(f"Python {sys.version.split()[0]}")
PY

python3 -m venv .venv
.venv/bin/pip install --upgrade pip
.venv/bin/pip install -e ".[dev]"
.venv/bin/ruff check .
.venv/bin/mypy src
.venv/bin/pytest
.venv/bin/python - <<'PY'
from natural_language_data_analyst.api import app
print(f"Loaded FastAPI app: {app.title}")
PY

cat <<'EOF'

Local validation complete.

Run the API:
  .venv/bin/uvicorn natural_language_data_analyst.api:app --reload

Check endpoints:
  curl http://127.0.0.1:8000/healthz
  curl http://127.0.0.1:8000/readiness
EOF
