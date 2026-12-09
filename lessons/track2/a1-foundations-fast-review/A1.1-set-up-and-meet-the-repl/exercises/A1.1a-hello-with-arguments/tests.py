"""Hidden tests for exercise A1.1a, "Hello, with arguments".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Greets Ada', argv=['Ada'])
def test_greets_ada():
    assert 'hello' in out.lower() and 'Ada' in out, 'With the argument Ada, the output should greet Ada'


@case('Uses every argument', argv=['Ada', 'Lovelace'])
def test_uses_every_argument():
    assert 'Ada Lovelace' in out, 'With two arguments, greet the full name: Ada Lovelace'


@case('Usage message without a name', argv=[])
def test_usage_message_without_a_name():
    try:
        p = rerun(argv=[])
    except SystemExit as e:
        p = getattr(e, 'printed', '')
    assert 'usage' in p.lower(), 'With no argument, print a usage message that contains the word usage'
