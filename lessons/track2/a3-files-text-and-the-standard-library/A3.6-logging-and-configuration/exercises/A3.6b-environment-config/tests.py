"""Hidden tests for exercise A3.6b, "Environment config".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Reads settings with defaults')
def test_reads_settings_with_defaults():
    c = load_config({'DATABASE_URL': 'sqlite:///app.db', 'API_KEY': 'abc'})
    assert c['port'] == 8000, 'PORT should default to 8000 (as a number)'
    assert c['debug'] is False, 'DEBUG should default to False'
    assert c['database_url'] == 'sqlite:///app.db' and c['api_key'] == 'abc', 'Keep the required values'


@case('Truthy DEBUG and custom PORT')
def test_truthy_debug_and_custom_port():
    c = load_config({'DATABASE_URL': 'x', 'API_KEY': 'y', 'DEBUG': 'Yes', 'PORT': '9000'})
    assert c['debug'] is True and c['port'] == 9000, 'DEBUG=Yes should be True and PORT=9000 the number 9000'
    c2 = load_config({'DATABASE_URL': 'x', 'API_KEY': 'y', 'DEBUG': 'false'})
    assert c2['debug'] is False, 'DEBUG=false should be False'


@case('Missing settings raise ConfigError')
def test_missing_settings_raise_configerror():
    try:
        load_config({'DATABASE_URL': 'x'})
    except ConfigError as e:
        assert 'API_KEY' in str(e), 'The message should name the missing setting API_KEY'
    else:
        raise AssertionError('A missing API_KEY should raise ConfigError')
    try:
        load_config({'DATABASE_URL': 'x', 'API_KEY': 'y', 'PORT': 'eighty'})
    except ConfigError:
        pass
    else:
        raise AssertionError('PORT=eighty should raise ConfigError')
