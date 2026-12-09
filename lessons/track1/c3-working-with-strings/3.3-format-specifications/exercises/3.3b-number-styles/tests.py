"""Hidden tests for exercise 3.3b, "Number styles".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Thousands separator')
def test_thousands_separator():
    assert '1,234,567' in out, 'Show the number with commas: 1,234,567...'


@case('Percentage')
def test_percentage():
    import re
    assert re.search(r'12(\.\d+)?\s?%', out), 'As a percentage of 10,000,000 it is about 12.35%'


@case('Scientific notation')
def test_scientific_notation():
    import re
    assert re.search(r'1\.\d+e\+0?6', out, re.I), 'In scientific notation it looks like 1.234568e+06'


@case('Zero-padded to 15')
def test_zero_padded_to_15():
    import re
    assert any(len(t) == 15 and t.startswith('0') and '1234567' in t for t in re.findall(r'[0-9.]+', out)), 'Pad with zeros to exactly 15 characters, like 00001234567.891'
