"""Hidden tests for exercise 6.4b, "Spread it out".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Items printed with your separator')
def test_items_printed_with_your_separator():
    lists = [v for v in ns.values() if isinstance(v, list) and v]
    dicts = [v for v in ns.values() if isinstance(v, dict) and ('sep' in v or 'end' in v)]
    assert lists, 'Keep the values to print in a list'
    assert dicts, 'Keep sep and end in a dictionary'
    ok = any(d.get('sep', ' ').join(map(str, l)) in out for l in lists for d in dicts)
    assert ok, 'Unpack the list with * and the dictionary with ** so the items are joined by your sep'


@case('End text used')
def test_end_text_used():
    dicts = [v for v in ns.values() if isinstance(v, dict) and 'end' in v]
    assert not dicts or any(d['end'].strip() in out for d in dicts if d['end'].strip()), 'The end value from the dictionary should appear after the items'
