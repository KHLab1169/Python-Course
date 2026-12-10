"""Hidden tests for exercise A1.6b, "Anagram groups".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Finds the groups')
def test_finds_the_groups():
    r = anagram_groups(['listen', 'silent', 'enlist', 'google', 'banana', 'stone', 'notes', 'onset'])
    got = {frozenset(g) for g in r}
    assert got == {frozenset(['listen', 'silent', 'enlist']), frozenset(['stone', 'notes', 'onset'])}, 'Expected two groups: listen/silent/enlist and stone/notes/onset, and no single-word groups'


@case('No groups')
def test_no_groups():
    assert list(anagram_groups(['cat', 'dog'])) == [], 'With no anagrams, return an empty list'
