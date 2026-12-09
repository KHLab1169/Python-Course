"""Hidden tests for exercise 10.2a, "Explore copy".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Lists public names')
def test_lists_public_names():
    assert 'deepcopy' in out, 'Print the public names of copy (they include deepcopy)'


@case('Shows where the source file is')
def test_shows_where_the_source_file_is():
    assert 'copy.py' in out, 'Print copy.__file__ to show where the module lives'
