"""Hidden tests for exercise 7.5r, "Refactor: Tidy an inventory class".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Adding')
def test_adding():
    inv = Inventory()
    inv.add('apple', 2)
    inv.add('apple', 3)
    inv.add('fig', 0)
    assert inv.report() == ['apple x5', 'fig x0'], inv.report()


@case('has')
def test_has():
    inv = Inventory()
    inv.add('fig', 0)
    inv.add('pear', 1)
    assert inv.has('pear') is True and inv.has('fig') is False and inv.has('kiwi') is False


@case('Cleaned up', static=True)
def test_cleaned_up():
    from pro_notes import pro_notes
    _left = [n for n in pro_notes(code) if n['rule'] in ['countget', 'retbool', 'comp', 'fstr', 'items']]
    assert not _left, 'Still to clean up: ' + '; '.join('line %d: %s' % (n['line'], n['title']) for n in _left)
