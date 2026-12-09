# --- config.py ---
from functools import lru_cache

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="NOTES_", env_file=".env",
                                      env_file_encoding="utf-8", extra="ignore")
    database_url: str = "sqlite:///notes.db"
    secret_key: SecretStr                      # required: no default on purpose
    token_ttl_minutes: int = Field(default=60, ge=5, le=24 * 60)
    debug: bool = False


@lru_cache
def get_settings() -> Settings:
    return Settings()

# --- .env.example ---
# Copy to .env and fill in real values. .env is never committed.
NOTES_SECRET_KEY=change-me
NOTES_DATABASE_URL=sqlite:///notes.db
NOTES_TOKEN_TTL_MINUTES=60
NOTES_DEBUG=false

# --- .gitignore ---
.env
.venv/
__pycache__/

# --- main.py ---
import os

from fastapi import Depends, FastAPI
from pydantic import ValidationError

from config import Settings, get_settings

app = FastAPI()


@app.get("/health")
def health(settings: Settings = Depends(get_settings)):
    return {"status": "ok", "debug": settings.debug, "token_ttl": settings.token_ttl_minutes}


if __name__ == "__main__":
    from fastapi.testclient import TestClient

    os.environ.pop("NOTES_SECRET_KEY", None)
    try:
        Settings()
    except ValidationError as e:
        err = e.errors()[0]
        print("startup refused:", err["loc"][0], "-", err["msg"])

    os.environ["NOTES_SECRET_KEY"] = "s3cret-from-the-environment"
    os.environ["NOTES_TOKEN_TTL_MINUTES"] = "30"
    settings = get_settings()
    print(settings)  # the secret is masked
    assert settings.secret_key.get_secret_value() == "s3cret-from-the-environment"

    client = TestClient(app)
    print(client.get("/health").json())

    # tests can swap settings without touching the environment
    app.dependency_overrides[get_settings] = lambda: Settings(secret_key="test", debug=True)
    print(client.get("/health").json())
