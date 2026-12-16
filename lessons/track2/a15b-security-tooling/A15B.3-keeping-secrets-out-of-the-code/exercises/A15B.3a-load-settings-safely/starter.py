# --- settings.py ---
from dataclasses import dataclass


class SettingsError(Exception):
    pass


@dataclass
class Settings:
    secret_key: str
    database_url: str
    debug: bool = False
    port: int = 8000


def load_settings(env):
    return Settings(env["SECRET_KEY"], env["DATABASE_URL"])
# --- test_settings.py ---
import pytest

from settings import SettingsError, load_settings
