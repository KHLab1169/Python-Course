# Containerise a small service

On your computer, take any small web app from this course (the FastAPI or Flask one). Write a Dockerfile that uses a slim Python base image, installs dependencies before copying the code (so the layer is cached), runs as a non-root user and starts the server. Add a /health route, build the image, run it with settings passed by -e or --env-file, and check the health route with curl. Note the image size and one thing you would change before running it in production.

## Hints

- Order the Dockerfile so things that change rarely come first: base image, dependencies, then your code.
- Create a user with RUN useradd and switch with USER before CMD; pass settings with -e NAME=value.
- docker build -t app . then docker run -p 8000:8000 -e DATABASE_URL=... app, and curl localhost:8000/health.

## Explanation

A container image is how most teams ship Python services, and the Dockerfile is often part of a take-home task.

## Checklist

- A Dockerfile with a slim base image and dependencies installed before the code is copied
- The container runs as a non-root user
- Settings are passed in from the environment, not written in the image
- A /health route answers inside the running container
- One production improvement is named
