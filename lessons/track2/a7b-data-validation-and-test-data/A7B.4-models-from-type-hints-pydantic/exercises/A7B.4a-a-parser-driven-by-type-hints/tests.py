"""Hidden tests for exercise A7B.4a, "A parser driven by type hints".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Simple fields, with int coercion')
def test_simple_fields__with_int_coercion():
    import dataclasses
    from dataclasses import dataclass, field


    @dataclass
    class Tag:
        name: str
        weight: float = 1.0


    @dataclass
    class Item:
        sku: str
        quantity: int
        tags: list[Tag] = field(default_factory=list)


    @dataclass
    class Order:
        customer: str
        express: bool
        items: list[Item]
        note: str | None = None


    def problems(cls, raw):
        try:
            from_dict(cls, raw)
        except ParseError as error:
            return list(error.errors)
        raise AssertionError(f"from_dict({cls.__name__}, {raw!r}) should raise ParseError")

    got = from_dict(Tag, {"name": "red"})
    assert got == Tag("red", 1.0), f"from_dict(Tag, {{'name': 'red'}}) should give Tag('red', 1.0), got {got!r}"
    got = from_dict(Item, {"sku": "A-1", "quantity": "42"})
    assert got == Item("A-1", 42, []), f"'42' should become 42 for an int field, got {got!r}"
    got = from_dict(Tag, {"name": "x", "weight": 2})
    assert got.weight == 2.0 and isinstance(got.weight, float), f"an int for a float field should become a float, got {got.weight!r}"


@case('Nested dataclasses, lists and optional fields')
def test_nested_dataclasses__lists_and_optional_fields():
    import dataclasses
    from dataclasses import dataclass, field


    @dataclass
    class Tag:
        name: str
        weight: float = 1.0


    @dataclass
    class Item:
        sku: str
        quantity: int
        tags: list[Tag] = field(default_factory=list)


    @dataclass
    class Order:
        customer: str
        express: bool
        items: list[Item]
        note: str | None = None


    def problems(cls, raw):
        try:
            from_dict(cls, raw)
        except ParseError as error:
            return list(error.errors)
        raise AssertionError(f"from_dict({cls.__name__}, {raw!r}) should raise ParseError")

    raw = {"customer": "ana", "express": True, "items": [{"sku": "A", "quantity": 1, "tags": [{"name": "gift", "weight": 0.5}]}], "note": None}
    want = Order("ana", True, [Item("A", 1, [Tag("gift", 0.5)])], None)
    got = from_dict(Order, raw)
    assert got == want, f"expected {want!r}, got {got!r}"
    assert from_dict(Order, {**raw, "note": "leave at door"}).note == "leave at door"


@case('Errors carry paths, at every level')
def test_errors_carry_paths__at_every_level():
    import dataclasses
    from dataclasses import dataclass, field


    @dataclass
    class Tag:
        name: str
        weight: float = 1.0


    @dataclass
    class Item:
        sku: str
        quantity: int
        tags: list[Tag] = field(default_factory=list)


    @dataclass
    class Order:
        customer: str
        express: bool
        items: list[Item]
        note: str | None = None


    def problems(cls, raw):
        try:
            from_dict(cls, raw)
        except ParseError as error:
            return list(error.errors)
        raise AssertionError(f"from_dict({cls.__name__}, {raw!r}) should raise ParseError")

    raw = {"customer": 7, "express": "yes", "items": [{"sku": "A", "quantity": 1}, {"sku": "B", "quantity": "two", "tags": [{"name": "x"}, {"name": "y", "weight": True}]}]}
    want = ["customer: expected a str", "express: expected a bool", "items[1].quantity: expected an int", "items[1].tags[1].weight: expected a float"]
    got = problems(Order, raw)
    assert got == want, f"expected {want}, got {got}"


@case('Missing, unknown and wrongly shaped values')
def test_missing__unknown_and_wrongly_shaped_values():
    import dataclasses
    from dataclasses import dataclass, field


    @dataclass
    class Tag:
        name: str
        weight: float = 1.0


    @dataclass
    class Item:
        sku: str
        quantity: int
        tags: list[Tag] = field(default_factory=list)


    @dataclass
    class Order:
        customer: str
        express: bool
        items: list[Item]
        note: str | None = None


    def problems(cls, raw):
        try:
            from_dict(cls, raw)
        except ParseError as error:
            return list(error.errors)
        raise AssertionError(f"from_dict({cls.__name__}, {raw!r}) should raise ParseError")

    got = problems(Order, {"customer": "ana", "items": "A", "zip": 1, "Note": "x"})
    want = ["express: missing", "items: expected a list", "Note: unknown field", "zip: unknown field"]
    assert got == want, f"expected {want}, got {got}"
    got = problems(Order, {"customer": "ana", "express": False, "items": ["A", {"sku": "B"}], "note": 5})
    want = ["items[0]: expected an object", "items[1].quantity: missing", "note: expected a str"]
    assert got == want, f"expected {want}, got {got}"
    got = problems(Item, {"sku": "A", "quantity": True})
    assert got == ["quantity: expected an int"], f"True is a bool, not an int: expected ['quantity: expected an int'], got {got}"
