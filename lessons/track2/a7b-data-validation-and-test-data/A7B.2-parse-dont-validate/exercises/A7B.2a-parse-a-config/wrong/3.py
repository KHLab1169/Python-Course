from dataclasses import dataclass


class ConfigError(Exception):
    """Raised with every problem found; the list is in .errors."""

    def __init__(self, errors):
        super().__init__("; ".join(errors))
        self.errors = errors


@dataclass(frozen=True)
class Config:
    host: str = "localhost"
    port: int = 8000
    debug: bool = False
    tags: tuple = ()


TRUE, FALSE = {"true", "1", "yes", "on"}, {"false", "0", "no", "off"}


def parse_config(raw):
    """Turn a dictionary of strings (or already-typed values) into a Config, or raise ConfigError."""
    errors, values = [], {}
    for key in sorted(set(raw) - {"host", "port", "debug", "tags"}):
        errors.append(f"{key}: unknown key")
    if "host" in raw:
        host = raw["host"]
        if not isinstance(host, str) or not host.strip():
            errors.append("host: must be a non-empty string")
        else:
            values["host"] = host.strip()
    if "port" in raw:
        port = raw["port"]
        try:
            if isinstance(port, bool) or isinstance(port, float):
                raise ValueError
            port = int(port.strip() if isinstance(port, str) else port)
        except (TypeError, ValueError):
            raise ConfigError([f"port: must be a whole number, got {raw['port']!r}"])
        else:
            if 1 <= port <= 65535:
                values["port"] = port
            else:
                errors.append(f"port: must be between 1 and 65535, got {port}")
    if "debug" in raw:
        debug = raw["debug"]
        word = debug.strip().lower() if isinstance(debug, str) else debug
        if word is True or word in TRUE:
            values["debug"] = True
        elif word is False or word in FALSE:
            values["debug"] = False
        else:
            errors.append(f"debug: must be true or false, got {debug!r}")
    if "tags" in raw:
        tags = raw["tags"]
        parts = tags.split(",") if isinstance(tags, str) else tags if isinstance(tags, list) else None
        if parts is None or not all(isinstance(p, str) for p in parts):
            errors.append("tags: must be a comma-separated string or a list of strings")
        else:
            values["tags"] = tuple(p.strip() for p in parts if p.strip())
    if errors:
        raise ConfigError(errors)
    return Config(**values)


if __name__ == "__main__":
    print(parse_config({"port": "8080", "debug": "yes", "tags": "web, api"}))
