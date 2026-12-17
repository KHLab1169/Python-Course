"""Hidden tests for exercise A7.2b, "TypedDict and Literal".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('A TypedDict for the payload')
def test_a_typeddict_for_the_payload():
    from typing import is_typeddict
    models = [value for value in ns.values() if is_typeddict(value)]
    assert models, "Describe the payload in a class based on TypedDict"
    assert any(len(m.__annotations__) >= 2 for m in models), "The TypedDict should list the payload's keys"


@case('A Literal for the mode')
def test_a_literal_for_the_mode():
    import typing
    def is_literal(hint):
        hint = getattr(hint, "__value__", hint)  # type Mode = Literal[...]
        return typing.get_origin(hint) is typing.Literal or any(is_literal(part) for part in typing.get_args(hint) if not isinstance(part, str))
    found = []
    for function in list(ns.values()):
        if callable(function) and getattr(function, "__module__", "") == ns["__name__"] and not isinstance(function, type):
            found += [name for name, hint in typing.get_type_hints(function).items() if name != "return" and is_literal(hint)]
    assert found, 'No function has a parameter with a Literal type, such as mode: Literal["draft", "publish"]'
