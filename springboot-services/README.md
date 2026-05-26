# Spring Boot Services

This folder contains the Spring Boot microservice modules for the HireSense AI platform.

## Build all services

```bash
cd springboot-services
mvn clean install
```

## Run a single service

For example, to run the resume service:

```bash
cd springboot-services/resume-service
mvn spring-boot:run
```

## Available services

- `api-gateway`
- `auth-service`
- `resume-service`
- `job-service`
- `interview-service`
- `notification-service`
