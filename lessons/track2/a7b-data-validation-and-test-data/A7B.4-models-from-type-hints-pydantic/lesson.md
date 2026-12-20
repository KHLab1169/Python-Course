# Models from type hints: Pydantic

Let the type hints do the work: build a small parser that reads a dataclass's hints, then meet Pydantic, the library that does this properly and that FastAPI is built on.

## Idea

The parsers in A7B.2 were written field by field. Look at them side by side and the pattern is obvious: for each field, look at its type, convert the raw value to that type, and record an error with the field's path if that fails. The type is already written down in the class's hints. A **model library** reads those hints and generates the parser, so a class definition is all you write.

The standard library gives you the pieces. `dataclasses.fields(cls)` lists the fields, `typing.get_type_hints(cls)` gives their types as real objects, and `typing.get_origin` / `get_args` take apart types like `list[int]` (origin `list`, args `(int,)`) and `int | None`. A nested dataclass is handled by calling the same function again with a longer path. A hundred lines of this is a mini Pydantic, and writing it once makes the real library much less magic.

**Pydantic** is that library, fast and thorough. You subclass `BaseModel`, declare fields with type hints, and add constraints with `Field(gt=0, max_length=50)`. `Model.model_validate(data)` parses a dict (and `model_validate_json` parses JSON text); on failure it raises a `ValidationError` whose `.errors()` lists every problem with its location, like `("items", 2, "quantity")`. Custom rules go in methods decorated with `@field_validator("email")`, and rules about several fields at once in `@model_validator(mode="after")`. `model_dump()` turns a model back into plain data.

Pydantic's default mode is **lax**: `"8080"` becomes `8080` for an `int` field, which suits environment variables and query strings. `model_config = ConfigDict(strict=True)` turns that off, and `extra="forbid"` rejects unknown keys, like the parser in A7B.2. Pydantic is a compiled package; it runs on your computer and in FastAPI apps, while in this course's editor the autograded exercise builds the hint-driven parser yourself.

## How

- `for f in dataclasses.fields(cls): kind = hints[f.name]`, with `hints = typing.get_type_hints(cls)`.
- Defaults: `f.default is not dataclasses.MISSING` (or `f.default_factory`).
- `get_origin(list[int]) is list`, `get_args(list[int]) == (int,)`; `int | None` has origin `types.UnionType`.
- Recursion: `parse(kind, value, f"{path}.{name}")` when `dataclasses.is_dataclass(kind)`.
- Pydantic: `class Item(BaseModel): sku: str = Field(min_length=1); quantity: int = Field(ge=1)`; `Item.model_validate(raw)`; `except ValidationError as e: e.errors()`.

## Common mistakes

**Reading `__annotations__` directly.** With `from __future__ import annotations` the hints are strings; `get_type_hints` resolves them.

**Assuming lax coercion everywhere.** Pydantic turns `"1"` into `1` by default; use strict mode where that would hide a bug.

**Validation logic in the route or the caller.** Put it on the model, so every entry point gets it.

**Mutable defaults.** As with dataclasses, use `Field(default_factory=list)`, not `= []`.

## Key points

- Type hints can drive parsing: fields, hints, origin and args are all you need.
- Nested models parse recursively and carry a path.
- Pydantic: `BaseModel`, `Field` constraints, validators, `model_validate`, `ValidationError.errors()`.
- Choose lax or strict coercion, and forbid extra keys, on purpose.
