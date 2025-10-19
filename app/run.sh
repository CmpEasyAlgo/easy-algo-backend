#!/usr/bin/env bash
# Simple run script that reads env vars from .env and starts uvicorn with
# appropriate flags. Run this from the project root or make it executable and
# run from ./app.

set -euo pipefail

# Determine project root (parent of this script)
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"

# Load environment variables from .env if it exists
ENV_FILE="${SCRIPT_DIR}/.env"
if [ -f "$ENV_FILE" ]; then
  # shellcheck disable=SC1090
  set -a
  # shellcheck source=/dev/null
  . "$ENV_FILE"
  set +a
fi

# Default values
if [ -z "${ENV:-}" ]; then
  ENV=development
fi

if [ -z "${PORT:-}" ]; then
  PORT=8000
fi

# Export PYTHONPATH so 'app' package is importable
export PYTHONPATH="$PROJECT_ROOT"

# Decide whether to enable reload
RELOAD_FLAG=""
if [ "$ENV" = "development" ]; then
  RELOAD_FLAG="--reload"
fi

echo "Starting app (ENV=$ENV) on port $PORT"
exec uvicorn app.main:app --host 0.0.0.0 --port "$PORT" $RELOAD_FLAG
