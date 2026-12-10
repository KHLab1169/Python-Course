"""Hidden tests for exercise 5.6a, "Numbered list".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Numbered from 1')
def test_numbered_from_1():
    import re
    assert re.search(r'^\s*1\W*\s*\S', out, re.M) and not re.search(r'^\s*0\W', out, re.M), 'Number the list starting from 1 (enumerate with start=1)'


@case('Two lists side by side')
def test_two_lists_side_by_side():
    ls = [v for k, v in ns.items() if not k.startswith('__') and isinstance(v, list) and v]
    pairs = [(a, b) for a in ls for b in ls if a is not b and len(a) == len(b) and all(isinstance(x, str) for x in a)]
    assert pairs, 'Keep two lists of the same length, such as items and prices'
    lines = out.splitlines()
    assert any(all(any(str(x) in l and (str(y) in l or f'{y:.2f}' in l if isinstance(y, float) else str(y) in l) for l in lines) for x, y in zip(a, b)) for a, b in pairs), 'Print each item next to its partner from the other list using zip'
