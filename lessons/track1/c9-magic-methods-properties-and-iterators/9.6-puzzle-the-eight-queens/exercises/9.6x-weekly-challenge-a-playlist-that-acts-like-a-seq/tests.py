"""Hidden tests for exercise 9.6x, "Weekly challenge: A playlist that acts like a sequence".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Length and indexing')
def test_length_and_indexing():
    p = Playlist([('Intro', 65), ('Song', 360)])
    assert len(p) == 2 and p[1] == 'Song' and p[-1] == 'Song'


@case('Looping')
def test_looping():
    p = Playlist([('Intro', 65), ('Song', 360)])
    assert list(p) == ['Intro', 'Song']
    assert list(p) == ['Intro', 'Song'], 'Looping twice should work'


@case('Duration')
def test_duration():
    p = Playlist([('Intro', 65), ('Song', 360)])
    assert p.duration == '7:05', p.duration


@case('Empty')
def test_empty():
    assert Playlist([]).duration == '0:00' and len(Playlist([])) == 0


@case('duration is a property')
def test_duration_is_a_property():
    assert isinstance(Playlist.__dict__.get('duration'), property), 'Make duration a @property'
