# Dataclasses, enums and protocols

@dataclass options, frozen instances, Enum, and structural typing with Protocol.

## Idea

Much of what classes hold is plain data, and writing `__init__`, `__repr__` and `__eq__` by hand for each is tedious. **`@dataclass`** generates them from type-annotated fields. Options fine-tune it: `frozen=True` makes instances immutable (and hashable), `order=True` adds comparisons field by field, `slots=True` saves memory, and `field(default_factory=list)` gives each instance its own mutable default. A `__post_init__` method runs after the generated `__init__` for validation or derived fields, and `dataclasses.replace(obj, x=1)` copies with changes, the natural way to "modify" a frozen instance.

**Enum** defines a fixed set of named constants: `class Status(Enum): OPEN = 1`. Members are singletons, compare by identity, print readably, can be iterated, and catch typos (`Status.OPNE` fails immediately, while a string "opne" would slip through). `StrEnum` members are also strings, handy for JSON and databases. `match` works nicely with them.

**Protocol** (from `typing`) describes an interface by **structure**: any class with the right methods satisfies it, with no inheritance needed. It formalises duck typing for type checkers (module 7): a function that accepts a `SupportsClose` will accept a file, a socket or your own class, as long as it has `close()`.

## How

- `@dataclass class Item: name: str; qty: int = 1; tags: list[str] = field(default_factory=list)`.
- `@dataclass(frozen=True, order=True, slots=True)` as needed; `replace(obj, field=value)` to copy.
- `__post_init__(self)` validates or computes derived fields.
- `class Color(Enum): RED = auto()`; `Color["RED"]`, `Color(1)`, `list(Color)`; `StrEnum` for string values.
- `class Closer(Protocol): def close(self) -> None: ...`; add `@runtime_checkable` for `isinstance` checks.

## Common mistakes

**Mutable defaults in a dataclass** (`tags: list = []`). Python refuses; use `field(default_factory=list)`.

**Magic strings for states.** A typo goes unnoticed. Use an Enum.

**Inheriting from a Protocol to satisfy it.** Not needed: matching methods are enough.

## Key points

- `@dataclass` writes `__init__`, `__repr__` and `__eq__` from annotated fields.
- `frozen`, `order`, `field(default_factory=...)` and `__post_init__` cover most needs; `replace` copies.
- Enums give named, typo-proof constants; `StrEnum` doubles as strings.
- Protocols describe interfaces by structure: duck typing that type checkers understand.
