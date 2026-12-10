import os


class ConfigError(Exception):
    pass


def load_config(env=None):
    """Read DATABASE_URL and API_KEY (required), PORT (default 8000) and DEBUG (default false)
    from env (default os.environ). Raise ConfigError with a clear message when something is wrong."""
    pass
