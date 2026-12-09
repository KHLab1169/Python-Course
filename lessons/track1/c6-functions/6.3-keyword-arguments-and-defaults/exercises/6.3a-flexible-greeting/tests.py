"""Hidden tests for exercise 6.3a, "Flexible greeting".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Defaults work')
def test_defaults_work():
    def text_of(f, *a, **k):
        r, p = capture(f, *a, **k)
        return r if isinstance(r, str) else p
    t = text_of(hello, 'Ana')
    assert 'Hello' in t and 'Ana' in t and t.rstrip().endswith('!'), "hello('Ana') should give something like 'Hello, Ana!'"


@case('Greeting by position and punctuation by name')
def test_greeting_by_position_and_punctuation_by_name():
    def text_of(f, *a, **k):
        r, p = capture(f, *a, **k)
        return r if isinstance(r, str) else p
    t = text_of(hello, 'Ben', 'Good morning')
    assert 'Good morning' in t and 'Ben' in t, "hello('Ben', 'Good morning') should use the greeting you passed"
    t = text_of(hello, 'Cleo', punctuation='?')
    assert t.rstrip().endswith('?') and 'Hello' in t, "hello('Cleo', punctuation='?') should keep 'Hello' and end with '?'"


@case('Four calls')
def test_four_calls():
    assert len([l for l in out.splitlines() if l.strip()]) >= 4, 'Call hello four different ways and print each result'
