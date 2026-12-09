"""Hidden tests for exercise 9.2c, "Practice: A playlist with item access".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('len and indexing')
def test_len_and_indexing():
    p = Playlist(['Halo', 'Hey Jude', 'Imagine'])
    assert len(p) == 3 and p[0] == 'Halo' and p[-1] == 'Imagine'
    assert p[0:2] == ['Halo', 'Hey Jude'], 'A slice should return a list'


@case('Replace and delete')
def test_replace_and_delete():
    p = Playlist(['Halo', 'Hey Jude'])
    p[0] = 'Imagine'
    del p[1]
    assert len(p) == 1 and p[0] == 'Imagine'


@case('Only strings')
def test_only_strings():
    p = Playlist(['Halo'])
    try:
        p[0] = 42
    except TypeError:
        pass
    else:
        raise AssertionError('Assigning a non-string should raise TypeError')
    assert p[0] == 'Halo'


@case('Copies its input')
def test_copies_its_input():
    songs = ['Halo']
    p = Playlist(songs)
    p[0] = 'Imagine'
    assert songs == ['Halo'], 'Changing the playlist must not change the original list'


@case('Works in for loops and in')
def test_works_in_for_loops_and_in():
    p = Playlist(['a', 'b'])
    assert list(p) == ['a', 'b'] and 'b' in p
