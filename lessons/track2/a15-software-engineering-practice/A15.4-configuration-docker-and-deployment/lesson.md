# Configuration, Docker and deployment

Read settings from the environment and validate them at start-up, package a service in a small Docker image, and know what a health check, a rollout and a rollback are.

## Idea

Code is only useful once it is running somewhere, and the path from laptop to production is part of the job. The first rule is to keep **configuration out of the code**: database addresses, API keys and feature switches come from **environment variables**, so the same build runs in development, CI and production (the config rule of the Twelve-Factor App). Read and validate them once at start-up and fail loudly if something is missing; secrets live in a secret manager or the platform's settings, never in git.

A **container** packages the application with its exact Python version and dependencies, so "works on my machine" becomes "works everywhere the image runs". A **Dockerfile** is the recipe: a base image (`python:3.14-slim`), dependencies installed first so that layer is cached, then the code, a non-root user, and the start command. `docker build` makes an image, `docker run` starts a container, and `docker compose` starts several together (app, database, cache) for local development. Keep images small and free of secrets, and add a `.dockerignore`.

**Deployment** means getting a new image running safely. A **health check** endpoint lets the platform know the service is alive; a **rolling** or **blue-green** rollout replaces instances gradually and a **rollback** returns to the previous image when checks fail. Database changes ship as **migrations** (Alembic, Django migrations) that are applied before the new code needs them. CI builds and tests the image on every push, and CD deploys it, on platforms from a single VM to Kubernetes or a managed service such as Cloud Run, Fly.io or Render.

## How

- Settings from environment variables, validated at start-up; secrets never in git or the image.
- Dockerfile order: base image, dependencies, code, non-root USER, CMD.
- `docker build -t app .`, `docker run -p 8000:8000 --env-file .env app`, `docker compose up`.
- Expose `/health`; let the platform restart or roll back when it fails.
- Schema changes go through migrations, applied before the code that needs them.

## Common mistakes

**Secrets in the repository or baked into the image.** Pass them in at run time.

**COPY . . before installing dependencies.** Every code change reinstalls everything.

**Running as root in the container.** A bug in the app then has root's powers.

**Deploying code that needs a schema change before the migration has run.**

## Key points

- Config comes from the environment; validate it at start-up.
- A Dockerfile builds a repeatable image; order layers from least to most often changed.
- Health checks drive restarts and rollbacks.
- CI builds and tests; CD rolls out and can roll back.
