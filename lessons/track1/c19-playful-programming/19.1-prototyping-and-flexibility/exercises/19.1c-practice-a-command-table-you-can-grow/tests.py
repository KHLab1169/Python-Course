"""Hidden tests for exercise 19.1c, "Practice: A command table you can grow".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Counting')
def test_counting():
    assert run(["add 5", "sub 2", "show"]) == ["3"]
    assert run(["add 10", "reset", "add 1", "show"]) == ["1"]
    assert run(["sub 4", "show", "add -6", "show"]) == ["-4", "-10"], "negative numbers work"


@case('Case, spaces and blank lines')
def test_case_spaces_and_blank_lines():
    assert run(["  ADD 2 ", "", "Show"]) == ["2"]


@case('Mistakes are reported and skipped')
def test_mistakes_are_reported_and_skipped():
    assert run(["add 5", "jump", "show"]) == ["unknown: jump", "5"]
    assert run(["add", "add x", "add 1", "show"]) == ["bad number: add", "bad number: add x", "1"]


@case('Not quite a number')
def test_not_quite_a_number():
    assert run(["add --5", "sub 1.5", "show"]) == ["bad number: add --5", "bad number: sub 1.5", "0"]


@case('A dict of commands')
def test_a_dict_of_commands():
    assert isinstance(COMMANDS, dict) and {"add", "sub", "reset"} <= set(COMMANDS), "keep add, sub and reset in a dict called COMMANDS"
    assert all(callable(COMMANDS[name]) for name in ("add", "sub", "reset")), "each entry in COMMANDS should be a function"
    COMMANDS["double"] = lambda counter, arg: counter * 2
    try:
        assert run(["add 3", "double", "show"]) == ["6"], "run should look commands up in COMMANDS, so a new entry is a new command"
    finally:
        del COMMANDS["double"]
