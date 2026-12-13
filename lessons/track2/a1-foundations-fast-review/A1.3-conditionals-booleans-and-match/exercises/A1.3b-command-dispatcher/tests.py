"""Hidden tests for exercise A1.3b, "Command dispatcher".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('go north')
def test_go_north():
    r = handle('go north')
    assert isinstance(r, str) and 'north' in r.lower(), 'handle("go north") should return a reply that mentions north'


@case('take lamp')
def test_take_lamp():
    r = handle('take lamp')
    assert isinstance(r, str) and 'lamp' in r.lower(), 'handle("take lamp") should return a reply that mentions the lamp'
    default = handle('xyzzy lamp')
    assert r.replace('take', '') != default.replace('xyzzy', ''), 'take lamp got the same reply as an unknown command: add a case for ["take", item]'


@case('quit and unknown commands differ')
def test_quit_and_unknown_commands_differ():
    q = handle('quit'); u = handle('dance wildly')
    assert isinstance(q, str) and isinstance(u, str) and q and u, 'Return a reply string for quit and for unknown commands'
    assert q != u, 'quit should get a different reply from an unknown command'
    assert q.replace('quit', '') != handle('xyzzy').replace('xyzzy', ''), 'quit got the same reply as an unknown command: add a case for ["quit"]'
    assert u != handle('go north'), 'Unknown commands need their own default reply'
