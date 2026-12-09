from pydantic import Field, SecretStr, ValidationError
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="NOTES_")
    database_url: str = "sqlite:///notes.db"
    debug: bool = False
    workers: int = Field(default=2, ge=1, le=32)
    api_key: SecretStr

import os
os.environ.update({"NOTES_API_KEY": "s3cr3t-value", "NOTES_DEBUG": "yes", "NOTES_WORKERS": "4"})
settings = Settings()
print(settings.database_url, settings.debug, settings.workers)
print(settings.api_key, "| repr:", repr(settings.api_key))
print("real value only on request:", settings.api_key.get_secret_value()[:3] + "...")

os.environ["NOTES_WORKERS"] = "lots"
del os.environ["NOTES_API_KEY"]
try:
    Settings()
except ValidationError as error:
    for e in error.errors():
        print(f"config error: {e['loc'][0]}: {e['msg']}")