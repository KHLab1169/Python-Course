"""Hidden tests for exercise 2.3b, "Guest check".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('A stranger is not invited', stdin='Zed Nobody\n')
def test_a_stranger_is_not_invited():
    lists = [v for k, v in ns.items() if not k.startswith('__') and isinstance(v, list) and v and all(isinstance(x, str) for x in v)]
    assert lists, 'Keep the guest names in a list'
    assert 'False' in out, 'For a name not on the list, show False'


@case('A guest is invited', stdin='Zed Nobody\n')
def test_a_guest_is_invited():
    lists = [v for k, v in ns.items() if not k.startswith('__') and isinstance(v, list) and v and all(isinstance(x, str) for x in v)]
    g = lists[0]
    assert 'True' in rerun(g[0] + '\n'), 'For a name on the list, show True'


@case('Count, first and last', stdin='Zed Nobody\n')
def test_count_first_and_last():
    lists = [v for k, v in ns.items() if not k.startswith('__') and isinstance(v, list) and v and all(isinstance(x, str) for x in v)]
    g = lists[0]
    assert str(len(g)) in out, 'Print how many guests there are'
    assert min(g) in out and max(g) in out, 'Print the alphabetically first and last names (min and max)'
