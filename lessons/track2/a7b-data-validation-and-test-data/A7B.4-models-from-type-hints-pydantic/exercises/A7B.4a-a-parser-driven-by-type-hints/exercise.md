# A parser driven by type hints

Write from_dict(cls, raw), which builds any dataclass from plain data (as json.loads gives it) using the dataclass's type hints, or raises the starter's ParseError with every problem. It must handle these field types:

- str, bool, float: the value must already be that type. A float field also accepts an int (giving a float); bool doesn't count as a number anywhere.
- int: an int (not a bool), or a string of digits such as "42" or "-3", converted.
- list[X]: a list, each item converted as X.
- X | None: None, or a value converted as X.
- Another dataclass: a dictionary, converted with the same rules.

Messages are "path: problem", where the path names the place: "customer", "items[2].quantity", "items[0].tags[1].weight". The problems are "expected an int" (or str, float, bool, a list, an object), "missing" for a field with no default that isn't there, and "unknown field" for keys the class doesn't have. Within an object, check fields in their declared order, then unknown keys in alphabetical order. Fields with defaults may be left out.

## Hints

- typing.get_type_hints(cls) gives each field's type; dataclasses.fields(cls) gives the fields in order, with .default and .default_factory (both dataclasses.MISSING when there is no default).
- Write a helper convert(kind, value, path, errors): typing.get_origin(kind) is list for list[X] (typing.get_args gives (X,)), and types.UnionType for X | None. dataclasses.is_dataclass(kind) means recurse.
- Share one errors list through the whole recursion, and only call cls(**values) when no new errors were added for that object.

## Explanation

The class definition now is the schema: add a field with a type, and parsing, checking and error messages come with it. Every Pydantic-style library is this idea plus many more types, faster code and better messages. Passing the path down and sharing one list of errors is the same pattern as A7B.2, now generated from the hints instead of written by hand.
