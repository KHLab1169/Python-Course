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


def load_config(env):
    """Build a Config from a mapping of environment variables, reporting every problem at once."""
    pass
