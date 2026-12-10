"""Hidden tests for exercise A4.4b, "Alternative constructors".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('from_string reads hours and minutes')
def test_from_string_reads_hours_and_minutes():
    assert Duration.from_string('3h20m').minutes == 200, "'3h20m' should be 200 minutes"
    assert Duration.from_string('45m').minutes == 45, "'45m' should be 45 minutes"
    assert Duration.from_string('2h').minutes == 120, "'2h' should be 120 minutes"


@case('from_string returns a Duration')
def test_from_string_returns_a_duration():
    assert isinstance(Duration.from_string('1h'), Duration), 'from_string should return a Duration (use cls)'


@case('bad text raises ValueError')
def test_bad_text_raises_valueerror():
    for bad in ['abc', '']:
        try:
            Duration.from_string(bad)
        except ValueError:
            continue
        raise AssertionError(f'from_string({bad!r}) should raise ValueError')


@case('format_minutes is a static helper')
def test_format_minutes_is_a_static_helper():
    r = Duration.format_minutes(65)
    assert isinstance(r, str) and '1' in r and '5' in r, 'format_minutes(65) should give text like 1h05m'
