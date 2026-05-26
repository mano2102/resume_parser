#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT_DIR"

if ! command -v docker >/dev/null 2>&1; then
  echo "ERROR: docker is not installed or not in PATH."
  exit 1
fi

echo "Stopping Docker Compose services..."
docker compose down

if command -v lsof >/dev/null 2>&1; then
  echo "Cleaning up service ports..."
  for port in 3000 8080 8081 8082 8083 8084 8085 8001 3306 6379 6333; do
    if lsof -iTCP:"$port" -sTCP:LISTEN -t >/dev/null 2>&1; then
      echo "Killing process on port $port"
      lsof -iTCP:"$port" -sTCP:LISTEN -t | xargs -r kill -9 || true
    fi
  done
else
  echo "Skipping port cleanup because lsof is not available."
fi

echo "Services stopped and cleanup complete."