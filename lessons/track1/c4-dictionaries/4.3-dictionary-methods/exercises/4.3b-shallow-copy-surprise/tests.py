"""Hidden tests for exercise 4.3b, "Shallow copy surprise".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Shallow copy shares the list')
def test_shallow_copy_shares_the_list():
    ds = [v for k, v in ns.items() if not k.startswith('__') and isinstance(v, dict) and any(isinstance(x, list) for x in v.values())]
    ids = [id(x) for d in ds for x in d.values() if isinstance(x, list)]
    assert len(ds) >= 2 and len(ids) != len(set(ids)), 'Make a shallow copy with .copy(): both dictionaries should share the same list'


@case('Deep copy is independent')
def test_deep_copy_is_independent():
    ds = [v for k, v in ns.items() if not k.startswith('__') and isinstance(v, dict) and any(isinstance(x, list) for x in v.values())]
    lists = [x for d in ds for x in d.values() if isinstance(x, list)]
    assert len({id(x) for x in lists}) >= 2, 'Use copy.deepcopy so one dictionary has its own separate list'
