# --- config.py ---
import pathlib

LEVELS = ("debug", "info", "warning", "error")


class ConfigError(Exception):
    pass


def from_env_or_file(env, name, problems):
    value, path = env.get(name), env.get(name + "_FILE")
    if value is not None and path:
        problems.append(f"set {name} or {name}_FILE, not both")
        return None
    if value is not None:
        if not value:
            problems.append(f"{name} is set but empty")
            return None
        return value
    if not path:
        return None
    try:
        text = pathlib.Path(path).read_text()
    except OSError:
        problems.append(f"{name}_FILE names a file that can't be read")
        return None
    text = text.removesuffix("\n")
    if not text:
        problems.append(f"{name}_FILE names an empty file")
        return None
    return text


def load_config(env):
    problems = []
    secret_key = from_env_or_file(env, "SECRET_KEY", problems)
    if secret_key is None and not any(p.startswith(("set SECRET_KEY", "SECRET_KEY")) for p in problems):
        problems.append("SECRET_KEY (or SECRET_KEY_FILE) is required")
    database_url = from_env_or_file(env, "DATABASE_URL", problems) or "sqlite:///shelf.db"
    level = env.get("LOG_LEVEL", "info").lower()
    if level not in LEVELS:
        problems.append(f"LOG_LEVEL must be debug, info, warning or error, not {level}")
    if problems:
        raise ConfigError("; ".join(problems))
    return {"SECRET_KEY": secret_key, "SQLALCHEMY_DATABASE_URI": database_url, "LOG_LEVEL": level}
# --- test_config.py ---
import pytest

from config import ConfigError, load_config


@pytest.fixture
def secret_file(tmp_path):
    path = tmp_path / "SECRET_KEY"
    path.write_text("from-a-file  \n")
    return str(path)


def test_from_variables_with_defaults():
    assert load_config({"SECRET_KEY": "k"}) == {
        "SECRET_KEY": "k", "SQLALCHEMY_DATABASE_URI": "sqlite:///shelf.db", "LOG_LEVEL": "info"
    }


def test_from_a_file_strips_one_newline_only(secret_file):
    assert load_config({"SECRET_KEY_FILE": secret_file})["SECRET_KEY"] == "from-a-file  "


def test_database_url_from_a_file(tmp_path):
    (tmp_path / "db").write_text("postgres://app:pw@db/app\n")
    config = load_config({"SECRET_KEY": "k", "DATABASE_URL_FILE": str(tmp_path / "db")})
    assert config["SQLALCHEMY_DATABASE_URI"] == "postgres://app:pw@db/app"


@pytest.mark.parametrize(
    "env, message",
    [
        ({}, "SECRET_KEY .or SECRET_KEY_FILE. is required"),
        ({"SECRET_KEY": "k", "SECRET_KEY_FILE": "/x"}, "not both"),
        ({"SECRET_KEY_FILE": "/does/not/exist"}, "can't be read"),
        ({"SECRET_KEY": "k", "LOG_LEVEL": "loud"}, "LOG_LEVEL must be"),
        ({"SECRET_KEY": ""}, "SECRET_KEY is set but empty"),
    ],
)
def test_problems(env, message):
    with pytest.raises(ConfigError, match=message):
        load_config(env)


def test_an_empty_file_is_an_error(tmp_path):
    (tmp_path / "empty").write_text("\n")
    with pytest.raises(ConfigError, match="empty file"):
        load_config({"SECRET_KEY_FILE": str(tmp_path / "empty")})


def test_every_problem_at_once_and_no_values():
    with pytest.raises(ConfigError) as error:
        load_config({"SECRET_KEY": "s3cret", "SECRET_KEY_FILE": "/x", "LOG_LEVEL": "LOUD-VALUE"})
    text = str(error.value)
    assert text.count(";") == 1
    assert "s3cret" not in text and "LOUD-VALUE" not in text


def test_log_level_ignores_capitals():
    assert load_config({"SECRET_KEY": "k", "LOG_LEVEL": "DEBUG"})["LOG_LEVEL"] == "debug"

# kubectl create secret generic shelf --from-literal=SECRET_KEY=$(python -c "import secrets; print(secrets.token_hex(32))")
# In the Deployment's container:
#   env:
#     - name: SECRET_KEY_FILE
#       value: /run/secrets/shelf/SECRET_KEY
#   volumeMounts:
#     - { name: secrets, mountPath: /run/secrets/shelf, readOnly: true }
# and in the Pod spec:
#   volumes:
#     - { name: secrets, secret: { secretName: shelf } }
