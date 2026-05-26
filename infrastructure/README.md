# Infrastructure Overview

This folder contains the Docker and infrastructure guidance for the AI recruitment platform.

## Local development

The root `docker-compose.yml` starts the following services:

- `ml-service` — FastAPI-based ML microservice
- `postgres` — relational storage for candidate and job metadata
- `redis` — caching and job coordination
- `qdrant` — vector database for semantic similarity search

## How to use

1. Run `docker compose up --build`
2. Access the ML service at `http://localhost:8001`
3. Configure the frontend and Spring Boot services to use the local data infrastructure endpoints

## Notes

- This compose configuration is intended for local developer workflows.
- Production infrastructure should be managed separately with cloud-native deployment patterns.
