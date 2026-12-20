"""Hidden tests for exercise A7B.2b, "Paths in nested errors".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('A valid order is parsed into dataclasses')
def test_a_valid_order_is_parsed_into_dataclasses():
    def problems(raw):
        try:
            parse_order(raw)
        except ParseError as error:
            return list(error.errors)
        raise AssertionError(f"parse_order({raw!r}) should raise ParseError, but returned an Order")

    got = parse_order({"customer": "ana", "items": [{"sku": "A-1", "quantity": 2}, {"sku": "B-2", "quantity": 1}]})
    assert got == Order("ana", (Item("A-1", 2), Item("B-2", 1))), f"parse_order gave {got}"
    assert isinstance(got.items, tuple), "items should be a tuple of Item objects"


@case('Errors in items carry their path')
def test_errors_in_items_carry_their_path():
    def problems(raw):
        try:
            parse_order(raw)
        except ParseError as error:
            return list(error.errors)
        raise AssertionError(f"parse_order({raw!r}) should raise ParseError, but returned an Order")

    got = problems({"customer": "ana", "items": [{"sku": "A", "quantity": 1}, {"sku": "", "quantity": 0}, "oops", {"sku": "C", "quantity": True}]})
    want = ["items[1].sku: must be a non-empty string", "items[1].quantity: must be a whole number of at least 1", "items[2]: must be an object", "items[3].quantity: must be a whole number of at least 1"]
    assert got == want, f"expected {want}, but got {got}"


@case('Top-level problems')
def test_top_level_problems():
    def problems(raw):
        try:
            parse_order(raw)
        except ParseError as error:
            return list(error.errors)
        raise AssertionError(f"parse_order({raw!r}) should raise ParseError, but returned an Order")

    assert problems({"items": []}) == ["customer: must be a non-empty string", "items: must be a non-empty list"], f"got {problems({'items': []})}"
    assert problems({"customer": "ana", "items": "A-1"}) == ["items: must be a non-empty list"]


@case('Every level is reported together')
def test_every_level_is_reported_together():
    def problems(raw):
        try:
            parse_order(raw)
        except ParseError as error:
            return list(error.errors)
        raise AssertionError(f"parse_order({raw!r}) should raise ParseError, but returned an Order")

    got = problems({"customer": "", "items": [{"quantity": 3}]})
    assert got == ["customer: must be a non-empty string", "items[0].sku: must be a non-empty string"], f"got {got}"
