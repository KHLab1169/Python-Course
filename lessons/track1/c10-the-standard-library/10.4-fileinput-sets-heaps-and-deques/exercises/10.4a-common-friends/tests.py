"""Hidden tests for exercise 10.4a, "Common friends".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Friends in common')
def test_friends_in_common():
    a, b = set(ns.get('mine', [])), set(ns.get('yours', []))
    assert a and b, 'Keep the two lists as mine and yours'
    lines = out.splitlines()
    want, other = a & b, (a | b) - (a & b)
    assert any(all(n in l for n in want) and not any(n in l for n in other) for l in lines), 'Print the friends in both lists (use &) on their own line'


@case('Only in the first list')
def test_only_in_the_first_list():
    a, b = set(ns.get('mine', [])), set(ns.get('yours', []))
    want, other = a - b, (a | b) - (a - b)
    assert any(all(n in l for n in want) and not any(n in l for n in other) for l in out.splitlines()), 'Print the friends only in mine (use -)'


@case('Everyone')
def test_everyone():
    a, b = set(ns.get('mine', [])), set(ns.get('yours', []))
    assert any(all(n in l for n in a | b) for l in out.splitlines()), 'Print everyone together (use |) on one line'
