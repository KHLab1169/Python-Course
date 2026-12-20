import dataclasses
import types
import typing


class ParseError(Exception):
    def __init__(self, errors):
        super().__init__("; ".join(errors))
        self.errors = errors


def _convert(kind, value, path, errors):
    origin, args = typing.get_origin(kind), typing.get_args(kind)
    if origin in (types.UnionType, typing.Union):
        if value is None and type(None) in args:
            return None
        inner = [a for a in args if a is not type(None)]
        return _convert(inner[0], value, path, errors)
    if dataclasses.is_dataclass(kind):
        if not isinstance(value, dict):
            errors.append(f"{path}: expected an object")
            return None
        return _build(kind, value, path, errors)
    if origin is list:
        if not isinstance(value, list):
            errors.append(f"{path}: expected a list")
            return None
        return [_convert(args[0], item, f"{path}[{i}]", errors) for i, item in enumerate(value)]
    if kind is bool:
        if isinstance(value, bool):
            return value
        errors.append(f"{path}: expected a bool")
        return None
    if kind is int:
        if isinstance(value, int) and not isinstance(value, bool):
            return value
        if isinstance(value, str) and value.strip().lstrip("-").isdigit():
            return int(value)
        errors.append(f"{path}: expected an int")
        return None
    if kind is float:
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            return float(value)
        errors.append(f"{path}: expected a float")
        return None
    if kind is str:
        if isinstance(value, str):
            return value
        errors.append(f"{path}: expected a str")
        return None
    raise TypeError(f"unsupported type {kind!r}")


def _build(cls, raw, prefix, errors):
    hints = typing.get_type_hints(cls)
    names = {f.name for f in dataclasses.fields(cls)}
    values = {}
    before = len(errors)
    for f in dataclasses.fields(cls):
        path = f"{prefix}.{f.name}" if prefix else f.name
        if f.name in raw:
            values[f.name] = _convert(hints[f.name], raw[f.name], path, errors)
        elif f.default is dataclasses.MISSING and f.default_factory is dataclasses.MISSING:
            errors.append(f"{path}: missing")
    for key in sorted(set(raw) - names):
        errors.append(f"{prefix}.{key}: unknown field" if prefix else f"{key}: unknown field")
    return cls(**values) if len(errors) == before else None


def from_dict(cls, raw):
    """Build a dataclass from plain data using its type hints, or raise ParseError with every problem."""
    errors = []
    result = _build(cls, raw, "", errors)
    if errors:
        raise ParseError(errors)
    return result


if __name__ == "__main__":
    @dataclasses.dataclass
    class Point:
        x: int
        y: int

    print(from_dict(Point, {"x": "3", "y": 4}))
