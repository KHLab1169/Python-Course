import types
import typing
from dataclasses import dataclass, fields


@dataclass
class Item:
    sku: str
    quantity: int
    tags: list[str]
    note: str | None = None


def describe(origin):
    if origin is None:
        return "none (a plain type)"
    if origin in (types.UnionType, typing.Union):
        return "a union"
    return origin.__name__


hints = typing.get_type_hints(Item)
for field in fields(Item):
    kind = hints[field.name]
    args = tuple(a.__name__ for a in typing.get_args(kind))
    print(f"{field.name:9} origin: {describe(typing.get_origin(kind)):20} args: {args}")
