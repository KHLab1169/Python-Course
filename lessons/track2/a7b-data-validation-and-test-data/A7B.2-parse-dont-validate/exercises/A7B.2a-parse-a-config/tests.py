"""Hidden tests for exercise A7B.2a, "Parse a config".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Text values are parsed into real types')
def test_text_values_are_parsed_into_real_types():
    def problems(raw):
        try:
            parse_config(raw)
        except ConfigError as error:
            return list(error.errors)
        except Exception as error:
            raise AssertionError(f"parse_config({raw!r}) should raise ConfigError, but raised {type(error).__name__}: {error}") from None
        raise AssertionError(f"parse_config({raw!r}) should raise ConfigError, but it returned a Config")

    got = parse_config({"host": " db.local ", "port": " 8080", "debug": "Yes", "tags": "web, api, ,"})
    want = Config(host="db.local", port=8080, debug=True, tags=("web", "api"))
    assert got == want, f"expected {want}, but parse_config gave {got}"
    assert parse_config({"debug": "OFF"}).debug is False and parse_config({"debug": "0"}).debug is False, "'OFF' and '0' should give debug=False"


@case('Defaults and already-typed values')
def test_defaults_and_already_typed_values():
    def problems(raw):
        try:
            parse_config(raw)
        except ConfigError as error:
            return list(error.errors)
        except Exception as error:
            raise AssertionError(f"parse_config({raw!r}) should raise ConfigError, but raised {type(error).__name__}: {error}") from None
        raise AssertionError(f"parse_config({raw!r}) should raise ConfigError, but it returned a Config")

    assert parse_config({}) == Config(), f"an empty dict should give the defaults, but parse_config gave {parse_config({})}"
    got = parse_config({"port": 9000, "debug": False, "tags": ["a", " b "]})
    assert got == Config(port=9000, debug=False, tags=("a", "b")), f"typed values should work too, but parse_config gave {got}"


@case('Bad values are refused with clear messages')
def test_bad_values_are_refused_with_clear_messages():
    def problems(raw):
        try:
            parse_config(raw)
        except ConfigError as error:
            return list(error.errors)
        except Exception as error:
            raise AssertionError(f"parse_config({raw!r}) should raise ConfigError, but raised {type(error).__name__}: {error}") from None
        raise AssertionError(f"parse_config({raw!r}) should raise ConfigError, but it returned a Config")

    got = problems({"port": "80a", "debug": "maybe"})
    assert got == ["port: must be a whole number, got '80a'", "debug: must be true or false, got 'maybe'"], f"got {got}"
    assert problems({"port": "70000"}) == ["port: must be between 1 and 65535, got 70000"], f"got {problems({'port': '70000'})}"
    for port in [True, 80.0]:
        assert problems({"port": port}) == [f"port: must be a whole number, got {port!r}"], f"port={port!r} should be refused, got {problems({'port': port})}"
    assert problems({"host": "  "}) == ["host: must be a non-empty string"]
    assert problems({"tags": 5}) == ["tags: must be a comma-separated string or a list of strings"]


@case('Unknown keys come first, and everything is reported')
def test_unknown_keys_come_first__and_everything_is_reported():
    def problems(raw):
        try:
            parse_config(raw)
        except ConfigError as error:
            return list(error.errors)
        except Exception as error:
            raise AssertionError(f"parse_config({raw!r}) should raise ConfigError, but raised {type(error).__name__}: {error}") from None
        raise AssertionError(f"parse_config({raw!r}) should raise ConfigError, but it returned a Config")

    got = problems({"prot": "9000", "Debug": "true", "port": "0"})
    want = ["Debug: unknown key", "prot: unknown key", "port: must be between 1 and 65535, got 0"]
    assert got == want, f"expected {want}, but got {got}"
