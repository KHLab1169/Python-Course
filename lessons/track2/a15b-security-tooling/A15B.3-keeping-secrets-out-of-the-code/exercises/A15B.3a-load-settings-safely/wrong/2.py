# --- settings.py ---
from dataclasses import dataclass, field
from urllib.parse import urlsplit, urlunsplit


class SettingsError(Exception):
    pass


def hide_password(url):
    parts = urlsplit(url)
    if parts.password is None:
        return url
    host = parts.hostname + (f":{parts.port}" if parts.port else "")
    return urlunsplit(parts._replace(netloc=f"{parts.username}:***@{host}"))


@dataclass(frozen=True)
class Settings:
    secret_key: str = field(repr=False)
    database_url: str = field(repr=False)
    debug: bool = False
    port: int = 8000

    def __repr__(self):
        return (f"Settings(secret_key=***, database_url={hide_password(self.database_url)!r}, "
                f"debug={self.debug}, port={self.port})")


def load_settings(env):
    problems = []
    secret_key = env.get("SECRET_KEY", "")
    if not secret_key:
        problems.append("SECRET_KEY is required")
    elif len(secret_key) < 32:
        problems.append("SECRET_KEY must be at least 32 characters")

    database_url = env.get("DATABASE_URL", "")
    if not database_url:
        problems.append("DATABASE_URL is required")

    debug_text = env.get("DEBUG", "false").strip().lower()
    if debug_text not in ("true", "false", "1", "0"):
        problems.append(f"DEBUG must be true, false, 1 or 0, not {debug_text}")

    port_text = env.get("PORT", "8000").strip()
    port = int(port_text) if port_text.isdigit() else 0
    if not 1 <= port <= 65535:
        problems.append("PORT must be a whole number from 1 to 65535")

    if problems:
        raise SettingsError("; ".join(problems))
    return Settings(secret_key, database_url, debug_text in ("true", "1"), port)
# --- test_settings.py ---
import pytest

from settings import SettingsError, load_settings

KEY = "k" * 32
URL = "postgres://app:Tr0ub4dor3@db:5432/app"
GOOD = {"SECRET_KEY": KEY, "DATABASE_URL": URL}


def test_defaults():
    s = load_settings(GOOD)
    assert (s.secret_key, s.database_url, s.debug, s.port) == (KEY, URL, False, 8000)


@pytest.mark.parametrize("text, value", [("true", True), ("TRUE", True), ("1", True), ("false", False), ("0", False)])
def test_debug_values(text, value):
    assert load_settings({**GOOD, "DEBUG": text}).debug is value


@pytest.mark.parametrize("port", ["1", "8080", "65535"])
def test_good_ports(port):
    assert load_settings({**GOOD, "PORT": port}).port == int(port)


@pytest.mark.parametrize(
    "changes, message",
    [
        ({"SECRET_KEY": ""}, "SECRET_KEY is required"),
        ({"SECRET_KEY": "short"}, "SECRET_KEY must be at least 32 characters"),
        ({"DATABASE_URL": ""}, "DATABASE_URL is required"),
        ({"DEBUG": "yes"}, "DEBUG must be"),
        ({"PORT": "0"}, "PORT must be"),
        ({"PORT": "65536"}, "PORT must be"),
        ({"PORT": "80a"}, "PORT must be"),
        ({"PORT": "-1"}, "PORT must be"),
    ],
)
def test_each_problem(changes, message):
    with pytest.raises(SettingsError, match=message):
        load_settings({**GOOD, **changes})


def test_every_problem_at_once():
    with pytest.raises(SettingsError) as error:
        load_settings({"DEBUG": "maybe", "PORT": "x"})
    assert str(error.value).count(";") == 3


def test_errors_never_show_values():
    with pytest.raises(SettingsError) as error:
        load_settings({"SECRET_KEY": "s3cr3t-but-short", "DATABASE_URL": URL, "DEBUG": "nope-value"})
    assert "s3cr3t" not in str(error.value) and "nope-value" not in str(error.value)


def test_repr_hides_secrets():
    text = repr(load_settings(GOOD))
    assert KEY not in text and "Tr0ub4dor3" not in text
    assert "postgres://app:***@db:5432/app" in text


def test_repr_of_a_url_without_a_password():
    assert "sqlite:///app.db" in repr(load_settings({**GOOD, "DATABASE_URL": "sqlite:///app.db"}))

# .env.example:
#   Copy to .env (which git ignores) and fill in real values.
#   SECRET_KEY=generate-with-python-c-import-secrets-print-secrets-token-hex-32
#   DATABASE_URL=postgres://user:password@localhost:5432/app
#   DEBUG=false
#   PORT=8000
# .gitignore:
#   .env
