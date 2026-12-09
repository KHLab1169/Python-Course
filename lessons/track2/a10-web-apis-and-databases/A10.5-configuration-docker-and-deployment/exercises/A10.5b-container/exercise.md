# Container

Write a Dockerfile, run the API in a container and deploy it to a free host.

## Hints

- Start from python:3.12-slim. Copy requirements.txt and pip install before copying your code, so Docker reuses the install layer when only code changes.
- Add a .dockerignore (.venv, .git, .env, caches), run as a non-root user, and start uvicorn with --host 0.0.0.0. 127.0.0.1 inside a container is unreachable from outside.
- Many hosts (Render, Fly.io, Railway) tell your app which port to use through a PORT variable and let you set other env vars in their dashboard. Read both from the environment.

## Explanation

Layer order is the main performance trick: dependencies change rarely, code changes constantly, so installing first keeps rebuilds fast. Binding to 0.0.0.0 is required inside a container, and reading PORT lets the same image run locally and on a host. Keeping .env out of the image (via .dockerignore) and passing settings at run time keeps secrets out of anything you push to a registry.

## Checklist

- Write a Dockerfile, run the API in a container and deploy it to a free host
