from dataclasses import dataclass


class ConfigError(Exception):
    """Raised with every problem found, one per line."""

    def __init__(self, problems):
        super().__init__("\n".join(problems))
        self.problems = problems


@dataclass(frozen=True)
class Config:
    database_url: str
    port: int = 8000
    debug: bool = False
    workers: int = 2


TRUE, FALSE = {"1", "true", "yes", "on"}, {"0", "false", "no", "off"}


def load_config(env):
    """Build a Config from a mapping of environment variables, reporting every problem at once."""
    problems, values = [], {}
    url = env.get("DATABASE_URL", "").strip()
    if not url:
        problems.append("DATABASE_URL is required")
    values["database_url"] = url
    for key, low, high in (("PORT", 1, 65535), ("WORKERS", 1, 64)):
        if key in env:
            try:
                number = int(env[key])
            except ValueError:
                problems.append(f"{key} must be a whole number, got {env[key]!r}")
                continue
            if not low <= number <= high:
                problems.append(f"{key} must be between {low} and {high}, got {number}")
            values[key.lower()] = number
    if "DEBUG" in env:
        text = env["DEBUG"].strip().lower()
        if text in TRUE | FALSE:
            values["debug"] = text in TRUE
        else:
            problems.append(f"DEBUG must be true or false, got {env['DEBUG']!r}")
    if problems:
        raise ConfigError(problems)
    return Config(**values)
