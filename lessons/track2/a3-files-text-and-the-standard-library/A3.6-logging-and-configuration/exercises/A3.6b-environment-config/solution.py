import os


class ConfigError(Exception):
    pass


REQUIRED = ["DATABASE_URL", "API_KEY"]
TRUTHY = {"1", "true", "yes", "on"}


def load_config(env=None):
    env = os.environ if env is None else env
    missing = [name for name in REQUIRED if not env.get(name)]
    if missing:
        raise ConfigError("missing required settings: " + ", ".join(missing))
    try:
        port = int(env.get("PORT", "8000"))
    except ValueError:
        raise ConfigError(f"PORT must be a whole number, got {env['PORT']!r}") from None
    return {
        "database_url": env["DATABASE_URL"],
        "api_key": env["API_KEY"],
        "port": port,
        "debug": env.get("DEBUG", "false").strip().lower() in TRUTHY,
    }


if __name__ == "__main__":
    good = {"DATABASE_URL": "sqlite:///app.db", "API_KEY": "abc123", "DEBUG": "Yes"}
    config = load_config(good)
    print({**config, "api_key": "***"})
    assert config["port"] == 8000 and config["debug"] is True
    for bad in [{}, {**good, "PORT": "eighty"}]:
        try:
            load_config(bad)
        except ConfigError as e:
            print("ConfigError:", e)