"""Hidden tests for exercise A15.4a, "Configuration from the environment".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('defaults')
def test_defaults():
    c = load_config({'DATABASE_URL': 'postgres://db/app'})
    assert (c.database_url, c.port, c.debug, c.workers) == ('postgres://db/app', 8000, False, 2), 'Only DATABASE_URL is required; the rest default to port 8000, debug False, workers 2; got ' + repr(c)


@case('values are converted')
def test_values_are_converted():
    c = load_config({'DATABASE_URL': ' sqlite:///x.db ', 'PORT': '9090', 'DEBUG': 'Yes', 'WORKERS': '8', 'HOME': '/root'})
    assert c == Config('sqlite:///x.db', 9090, True, 8), 'PORT and WORKERS become ints, DEBUG a bool, the URL is stripped and other variables are ignored; got ' + repr(c)
    assert load_config({'DATABASE_URL': 'x', 'DEBUG': 'off'}).debug is False and load_config({'DATABASE_URL': 'x', 'DEBUG': '1'}).debug is True, 'DEBUG accepts 1/true/yes/on and 0/false/no/off in any case'


@case('the config cannot be changed')
def test_the_config_cannot_be_changed():
    c = load_config({'DATABASE_URL': 'x'})
    try:
        c.port = 1
    except Exception:
        pass
    else:
        raise AssertionError('Config is frozen: settings are read once at start-up')


@case('every problem is reported at once')
def test_every_problem_is_reported_at_once():
    try:
        load_config({'PORT': 'http', 'DEBUG': 'maybe', 'WORKERS': '0'})
    except ConfigError as e:
        assert e.problems == ['DATABASE_URL is required', "PORT must be a whole number, got 'http'", 'WORKERS must be between 1 and 64, got 0', "DEBUG must be true or false, got 'maybe'"], 'Expected four problems in this order (URL, PORT, WORKERS, DEBUG); got ' + repr(e.problems)
        assert str(e).count('\n') == 3, 'str(error) lists one problem per line'
    else:
        raise AssertionError('Bad settings raise ConfigError')


@case('ranges and blank values')
def test_ranges_and_blank_values():
    c = load_config({'DATABASE_URL': 'x', 'PORT': '65535', 'WORKERS': '64'})
    assert (c.port, c.workers) == (65535, 64), 'The top of each range is allowed: port 65535 and 64 workers'
    for env, text in (({'DATABASE_URL': 'x', 'PORT': '70000'}, 'PORT must be between 1 and 65535, got 70000'), ({'DATABASE_URL': '   '}, 'DATABASE_URL is required'), ({'DATABASE_URL': 'x', 'WORKERS': '65'}, 'WORKERS must be between 1 and 64, got 65')):
        try:
            load_config(env)
        except ConfigError as e:
            assert e.problems == [text], f'For {env} expected [{text!r}]; got {e.problems!r}'
        else:
            raise AssertionError(f'{env} should raise ConfigError')
