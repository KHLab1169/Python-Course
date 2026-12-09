"""Hidden tests for exercise 7.4b, "Introspection".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Uses isinstance and hasattr')
def test_uses_isinstance_and_hasattr():
    import re
    assert re.search(r"\bisinstance\s*\(", code), "Use isinstance(thing, str) to test for strings"
    assert re.search(r"\bhasattr\s*\(", code), "Use hasattr(thing, 'append') to test for an append method"


@case('One line per object with the right answers')
def test_one_line_per_object_with_the_right_answers():
    things = next((v for v in ns.values() if isinstance(v, list) and len(v) >= 4 and any(isinstance(x, str) for x in v) and any(hasattr(x, "append") for x in v) and any(not isinstance(x, str) and not hasattr(x, "append") for x in v)), None)
    assert things, "Keep a list of mixed objects, with strings, a list and other things such as numbers or tuples"
    lines = [l for l in out.splitlines() if l.strip()]
    low = [l.lower() for l in lines]
    for x in things:
        want_s, want_a = isinstance(x, str), hasattr(x, "append")
        hits = [l for l, lo in zip(lines, low) if repr(x) in l or (isinstance(x, str) and x in l)]
        assert hits, f"Print a line for {x!r} that shows the object itself"
        l = hits[0].lower()
        assert str(want_s).lower() in l and str(want_a).lower() in l, f"For {x!r} the line should show string={want_s} and append={want_a}, for example: {x!r} string={want_s} append={want_a}"
