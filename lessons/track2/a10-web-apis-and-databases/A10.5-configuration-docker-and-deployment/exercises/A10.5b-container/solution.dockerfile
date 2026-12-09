# --- Dockerfile ---
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

# dependencies first: this layer is cached until requirements.txt changes
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

RUN useradd --create-home appuser
USER appuser

EXPOSE 8000
# sh -c so ${PORT} is expanded; most hosts set PORT, locally it falls back to 8000
CMD ["sh", "-c", "uvicorn main:app --host 0.0.0.0 --port ${PORT:-8000}"]

# --- .dockerignore ---
.venv
.git
.env
__pycache__
*.pyc
tests
*.db

# --- commands ---
# docker build -t todo-api .
# docker run --rm -p 8000:8000 --env-file .env todo-api
# curl http://localhost:8000/health
#
# Deploy (Render as an example; Fly.io and Railway are similar):
# 1. Push the repo to GitHub.
# 2. New > Web Service > pick the repo; it detects the Dockerfile.
# 3. Add NOTES_SECRET_KEY and any other settings under Environment.
# 4. Deploy, then open https://<your-service>.onrender.com/docs
# Free tiers sleep when idle and wipe local files: use a hosted Postgres
# (set NOTES_DATABASE_URL) rather than SQLite for anything you want to keep.
