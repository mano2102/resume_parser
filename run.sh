#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT_DIR"

if ! command -v docker >/dev/null 2>&1; then
  echo "ERROR: docker is not installed or not in PATH."
  exit 1
fi

if ! command -v docker-compose >/dev/null 2>&1 && ! docker compose version >/dev/null 2>&1; then
  echo "ERROR: docker compose is not available. Install Docker Compose or use Docker Desktop."
  exit 1
fi

echo "Building and starting all services with Docker Compose..."
docker compose up --build -d

echo "Waiting for services to start..."
docker compose ps

echo "All services are up (or starting). Use './stop.sh' to stop the stack."