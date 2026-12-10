"""Hidden tests for exercise 4.2b, "Template letter".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Three letters')
def test_three_letters():
    ds = [v for v in ns.values() if isinstance(v, dict) and 'name' in v and 'item' in v]
    for x in ns.values():
        if isinstance(x, list):
            ds += [d for d in x if isinstance(d, dict) and 'name' in d and 'item' in d]
    assert len(ds) >= 3, 'Store three customers as dictionaries with name and item keys'
    assert all(str(d['name']) in out and str(d['item']) in out for d in ds), 'Each customer should get a letter with their own name and item'


@case('No empty placeholders')
def test_no_empty_placeholders():
    import re
    assert not re.search(r'\{\w+\}', out), 'Fill the placeholders with format_map instead of printing them'
