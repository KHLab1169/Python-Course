"""Hidden tests for exercise 19.2c, "Practice: Settings with defaults and checks".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Values from the file')
def test_values_from_the_file():
    assert load_settings("[server]\nhost = 0.0.0.0\nport = 9000\ndebug = yes\nworkers = 8\n") == {"host": "0.0.0.0", "port": 9000, "debug": True, "workers": 8}


@case('Defaults')
def test_defaults():
    d = {"host": "127.0.0.1", "port": 8080, "debug": False, "workers": 4}
    assert load_settings("") == d, "an empty file gives every default"
    assert load_settings("[other]\nx = 1\n") == d, "no [server] section gives every default"
    assert load_settings("[server]\nport = 9000\ndebug = on\n") == dict(d, port=9000, debug=True)
    assert load_settings("[server]\ncolour = blue\n") == d, "unknown keys are ignored"


@case('Bad values name the key')
def test_bad_values_name_the_key():
    try:
        load_settings('[server]\nport = abc\n')
    except ValueError as e:
        assert 'port' in str(e), f'the message should name port: {e}'
    else:
        raise AssertionError('[server]\nport = abc\n' + ' should raise ValueError')
    try:
        load_settings('[server]\nport = 70000\n')
    except ValueError as e:
        assert 'port' in str(e), f'the message should name port: {e}'
    else:
        raise AssertionError('[server]\nport = 70000\n' + ' should raise ValueError')
    try:
        load_settings('[server]\nport = 0\n')
    except ValueError as e:
        assert 'port' in str(e), f'the message should name port: {e}'
    else:
        raise AssertionError('[server]\nport = 0\n' + ' should raise ValueError')
    try:
        load_settings('[server]\nworkers = 0\n')
    except ValueError as e:
        assert 'workers' in str(e), f'the message should name workers: {e}'
    else:
        raise AssertionError('[server]\nworkers = 0\n' + ' should raise ValueError')
    try:
        load_settings('[server]\ndebug = maybe\n')
    except ValueError as e:
        assert 'debug' in str(e), f'the message should name debug: {e}'
    else:
        raise AssertionError('[server]\ndebug = maybe\n' + ' should raise ValueError')
