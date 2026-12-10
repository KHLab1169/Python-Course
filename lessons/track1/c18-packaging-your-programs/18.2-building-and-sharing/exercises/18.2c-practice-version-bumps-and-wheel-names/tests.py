"""Hidden tests for exercise 18.2c, "Practice: Version bumps and wheel names".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Bumps')
def test_bumps():
    assert bump("1.4.2", "patch") == "1.4.3"
    assert bump("1.4.2", "minor") == "1.5.0"
    assert bump("1.4.2", "major") == "2.0.0"
    assert bump("0.9.9", "patch") == "0.9.10", "numbers, not digits: 9 + 1 is 10"
    assert bump("0.0.0", "minor") == "0.1.0"


@case('Bad versions and parts')
def test_bad_versions_and_parts():
    try:
        bump("1.4", "patch")
    except ValueError:
        pass
    else:
        raise AssertionError('bump("1.4", "patch") should raise ValueError')
    try:
        bump("1.4.2.1", "patch")
    except ValueError:
        pass
    else:
        raise AssertionError('bump("1.4.2.1", "patch") should raise ValueError')
    try:
        bump("1.x.2", "patch")
    except ValueError:
        pass
    else:
        raise AssertionError('bump("1.x.2", "patch") should raise ValueError')
    try:
        bump("1.-4.2", "minor")
    except ValueError:
        pass
    else:
        raise AssertionError('bump("1.-4.2", "minor") should raise ValueError')
    try:
        bump("1.4.2", "micro")
    except ValueError:
        pass
    else:
        raise AssertionError('bump("1.4.2", "micro") should raise ValueError')


@case('Wheel names')
def test_wheel_names():
    assert wheel_name("Tea-Timer", "1.5.0") == "tea_timer-1.5.0-py3-none-any.whl"
    assert wheel_name("my.cool__pkg", "0.1.0") == "my_cool_pkg-0.1.0-py3-none-any.whl"
    assert wheel_name("plain", "2.0.0") == "plain-2.0.0-py3-none-any.whl"
