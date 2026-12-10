"""Hidden tests for exercise A1.8b, "Config parser".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Parses keys and values')
def test_parses_keys_and_values():
    cfg = parse_config('# db\nhost = localhost\nport=5432\n\n')
    assert cfg == {'host': 'localhost', 'port': '5432'}, 'Expected {"host": "localhost", "port": "5432"} with comments and blank lines skipped'


@case('Value may contain =')
def test_value_may_contain():
    assert parse_config('name = app=prod')['name'] == 'app=prod', 'Split only on the first =, so name = app=prod gives app=prod'


@case('Malformed line names its number')
def test_malformed_line_names_its_number():
    try:
        parse_config('host=a\nthis line is wrong\n')
    except ValueError as e:
        assert '2' in str(e), 'The error message should name line 2'
    else:
        raise AssertionError('A line without = should raise ValueError')
