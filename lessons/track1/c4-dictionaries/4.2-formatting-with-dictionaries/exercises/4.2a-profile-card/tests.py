"""Hidden tests for exercise 4.2a, "Profile card".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Values appear on the card')
def test_values_appear_on_the_card():
    ds = [v for v in ns.values() if isinstance(v, dict) and len(v) >= 3]
    assert ds, 'Keep the person in a dictionary with at least name, city and age'
    assert all(str(x) in out for x in ds[0].values()), 'Every value from the dictionary should appear on the card'


@case('No empty placeholders')
def test_no_empty_placeholders():
    import re
    assert not re.search(r'\{\w+\}', out), 'Placeholders like {name} should be filled in, not printed'
