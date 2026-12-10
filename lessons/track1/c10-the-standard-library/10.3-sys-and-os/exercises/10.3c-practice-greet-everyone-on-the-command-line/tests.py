"""Hidden tests for exercise 10.3c, "Practice: Greet everyone on the command line".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Two names', argv=['Ada', 'Ben'])
def test_two_names():
    assert out.strip().split('\n') == ['Hello, Ada!', 'Hello, Ben!', '2 people greeted']


@case('One name', argv=['Cy'])
def test_one_name():
    assert out.strip().split('\n') == ['Hello, Cy!', '1 people greeted']


@case('No names', argv=[])
def test_no_names():
    assert out.strip() == 'usage: greet.py NAME...', 'With no arguments print the usage line'
    import re
    assert re.search(r'sys\.exit\(\s*1\s*\)', code), 'Exit with sys.exit(1) after the usage line'
