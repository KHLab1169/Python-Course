"""Hidden tests for exercise 10.7x, "Weekly challenge: Count the log levels".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Counts levels')
def test_counts_levels():
    assert level_counts(['[INFO] up', '[ERROR] disk', '[INFO] ok', 'no level']) == {'ERROR': 1, 'INFO': 2}


@case('Sorted keys')
def test_sorted_keys():
    assert list(level_counts(['[WARN] a', '[DEBUG] b', '[ERROR] c'])) == ['DEBUG', 'ERROR', 'WARN'], 'Keys should be in alphabetical order'


@case('Level must come first')
def test_level_must_come_first():
    assert level_counts(['x [WARN] late', '[warn] lower']) == {}


@case('Empty')
def test_empty():
    assert level_counts([]) == {}
