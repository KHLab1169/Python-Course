from dataclasses import dataclass


class ConfigError(Exception):
    def __init__(self, errors):
        super().__init__("; ".join(errors))
        self.errors = errors


@dataclass(frozen=True)
class Config:
    host: str = "localhost"
    port: int = 8000
    debug: bool = False
    tags: tuple = ()


def parse_config(raw):
    return Config(**raw)
