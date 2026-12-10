"""Hidden tests for exercise A14.4a, "Dependency names from pyproject.toml".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('normalize follows PEP 503')
def test_normalize_follows_pep_503():
    assert normalize('Django.REST-framework') == 'django-rest-framework', 'normalize("Django.REST-framework") should be "django-rest-framework"'
    assert normalize('typing_extensions') == 'typing-extensions', 'Underscores become -'
    assert normalize('a__b--c..d') == 'a-b-c-d', 'A run of separators becomes a single -'


@case('names without versions, extras or markers')
def test_names_without_versions_extras_or_markers():
    TOML = """
    [project]
    name = "shiftboard"
    version = "0.3.0"
    requires-python = ">=3.11"
    dependencies = [
        "Requests[socks]>=2.31",
        "typing_extensions; python_version < '3.11'",
        "Django.REST-framework~=3.15",
        "mypkg @ git+https://example.com/mypkg.git",
        "requests>=2.0",
    ]

    [project.optional-dependencies]
    test = ["pytest>=8", "pytest-cov"]
    docs = ["Sphinx", "furo"]
    """
    assert dependency_names(TOML) == ['django-rest-framework', 'mypkg', 'requests', 'typing-extensions'], 'Expected the four normalised names, sorted, each once; got ' + repr(dependency_names(TOML))


@case('optional dependencies only when asked')
def test_optional_dependencies_only_when_asked():
    TOML = """
    [project]
    name = "shiftboard"
    version = "0.3.0"
    requires-python = ">=3.11"
    dependencies = [
        "Requests[socks]>=2.31",
        "typing_extensions; python_version < '3.11'",
        "Django.REST-framework~=3.15",
        "mypkg @ git+https://example.com/mypkg.git",
        "requests>=2.0",
    ]

    [project.optional-dependencies]
    test = ["pytest>=8", "pytest-cov"]
    docs = ["Sphinx", "furo"]
    """
    got = dependency_names(TOML, extras=True)
    assert got == ['django-rest-framework', 'furo', 'mypkg', 'pytest', 'pytest-cov', 'requests', 'sphinx', 'typing-extensions'], 'extras=True adds every optional group; got ' + repr(got)


@case('projects without dependencies')
def test_projects_without_dependencies():
    assert dependency_names('[project]\nname = "x"\n') == [], 'No dependencies key gives []'
    assert dependency_names('[tool.ruff]\nline-length = 100\n') == [], 'No [project] table gives []'


@case('invalid TOML raises ValueError')
def test_invalid_toml_raises_valueerror():
    try:
        dependency_names('[project\nname = ')
    except ValueError:
        pass
    else:
        raise AssertionError('Invalid TOML should raise an error (tomllib.TOMLDecodeError is a ValueError)')
