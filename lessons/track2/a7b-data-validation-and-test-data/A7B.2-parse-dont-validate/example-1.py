from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    workers: int = 4
    timeout: float = 30.0
    verbose: bool = False


def parse_settings(raw):
    known, errors, values = {"workers": int, "timeout": float, "verbose": bool}, [], {}
    for key in sorted(set(raw) - set(known)):
        errors.append(f"{key}: unknown key")
    for key, kind in known.items():
        if key not in raw:
            continue
        text = raw[key]
        try:
            values[key] = text.lower() in ("true", "1") if kind is bool else kind(text)
        except ValueError:
            errors.append(f"{key}: not a valid {kind.__name__}: {text!r}")
    if errors:
        raise ValueError("; ".join(errors))
    return Settings(**values)


print(parse_settings({"workers": "8", "verbose": "true"}))
try:
    parse_settings({"workers": "eight", "timout": "5"})
except ValueError as error:
    print("refused:", error)
