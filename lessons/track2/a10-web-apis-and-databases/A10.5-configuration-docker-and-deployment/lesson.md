# Configuration, Docker and deployment

Settings from the environment, secrets hygiene, Dockerfiles and a first deployment.

## Idea

The same code runs in several places: your laptop, CI, staging, production. What differs between them (database URL, debug mode, API keys, allowed hosts) is **configuration**, and it belongs in the **environment**, not in the code. Reading settings from environment variables (the "twelve-factor" approach) means the same build moves unchanged between environments. **pydantic-settings** turns this into a typed class: each field reads the matching variable, converts and validates it, and fails at start-up with a clear message if something is missing or wrong.

**Secrets** need extra care. Never commit them: keep them in environment variables, a git-ignored `.env` file for local development, or the platform's secret store. Never log them, and give them a type like `SecretStr` so they print as `**********`. If a secret is ever committed, rotate it; deleting the commit is not enough.

**Docker** packages the application with its exact Python version and dependencies into an **image** that runs the same everywhere. A good Dockerfile starts from a slim Python image, installs dependencies before copying the code (so rebuilds reuse the cached layer), runs as a non-root user and starts the server. Deployment platforms then run that image, passing configuration as environment variables.

## How

- `class Settings(BaseSettings)` with typed fields; `model_config = SettingsConfigDict(env_prefix="APP_", env_file=".env")`.
- `SecretStr` for passwords and keys; `.get_secret_value()` only where needed.
- `.env` in `.gitignore`; commit a `.env.example` with dummy values.
- Dockerfile: slim base, copy dependency files, install, copy code, non-root user, `CMD`.
- `docker build -t notes-api .`; `docker run -p 8000:8000 -e APP_DATABASE_URL=... notes-api`.
- Health-check endpoint (`/health`) for the platform to probe.

## Common mistakes

**Secrets in code or in the image.** Anyone with the repository or image has them. Pass them at run time.

**Reading `os.environ` all over the code.** Validation is scattered and typos go unnoticed. Use one Settings class.

**Copying the code before installing dependencies in the Dockerfile.** Every code change reinstalls everything.

## Key points

- Configuration lives in the environment; one typed Settings class reads and validates it.
- Secrets: never committed, never logged, `SecretStr`, rotate if leaked.
- Docker packages the exact runtime; order layers for caching; run as non-root.
- The same image runs everywhere, configured by environment variables.
