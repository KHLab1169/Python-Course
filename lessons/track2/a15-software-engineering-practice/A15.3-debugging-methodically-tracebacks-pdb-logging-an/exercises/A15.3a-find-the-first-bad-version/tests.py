"""Hidden tests for exercise A15.3a, "Find the first bad version".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('finds the first bad version')
def test_finds_the_first_bad_version():
    versions = ['v1', 'v2', 'v3', 'v4', 'v5', 'v6']
    assert first_bad(versions, lambda v: v >= 'v4') == 'v4', 'With v4, v5 and v6 bad, the first bad one is v4'
    assert first_bad(versions, lambda v: True) == 'v1', 'If everything is bad, the first version is the answer'
    assert first_bad(versions, lambda v: v == 'v6') == 'v6', 'Only the newest is bad'


@case('nothing bad, nothing to check')
def test_nothing_bad_nothing_to_check():
    assert first_bad([1, 2, 3], lambda v: False) is None, 'No bad version gives None'
    assert first_bad([], lambda v: True) is None, 'An empty list gives None'


@case('every position works')
def test_every_position_works():
    for n in range(1, 40):
        for k in range(n + 1):
            got = first_bad(list(range(n)), lambda v: v >= k)
            assert got == (k if k < n else None), f'{n} versions with the first bad one at index {k}: got {got!r}'


@case('asks about few versions')
def test_asks_about_few_versions():
    class Probe:
        def __init__(self, first):
            self.first, self.calls = first, []
        def __call__(self, v):
            self.calls.append(v)
            return v >= self.first
    p = Probe(700_000)
    assert first_bad(range(1_000_000), p) == 700_000, 'A million versions, first bad one is 700000'
    assert len(p.calls) <= 20, f'is_bad was called {len(p.calls)} times; halving the range needs at most 20 for a million versions'
    assert len(set(p.calls)) == len(p.calls), 'Never test the same version twice'
