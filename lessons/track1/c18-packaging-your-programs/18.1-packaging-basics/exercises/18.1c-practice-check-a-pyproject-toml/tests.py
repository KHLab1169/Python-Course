"""Hidden tests for exercise 18.1c, "Practice: Check a pyproject.toml".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('A valid project')
def test_a_valid_project():
    assert check_project('[project]\nname = "tea-timer"\nversion = "1.4.0"\nrequires-python = ">=3.12"\ndependencies = ["click>=8"]\n\n[project.scripts]\ntea = "tea_timer.cli:main"\n') == {"name": "tea-timer", "version": "1.4.0", "scripts": {"tea": "tea_timer.cli:main"}}
    assert check_project('[project]\nname = "x"\nversion = "0.1"\n') == {"name": "x", "version": "0.1", "scripts": {}}, "no scripts table means no scripts"


@case('Broken files')
def test_broken_files():
    try:
        check_project('[project\nname = 1')
    except ValueError as e:
        assert str(e) == 'not valid TOML', 'say not valid TOML: ' + str(e)
    else:
        raise AssertionError('invalid TOML raises ValueError')
    try:
        check_project('[tool.black]\nline-length = 88\n')
    except ValueError as e:
        assert str(e) == 'no [project] table', str(e)
    else:
        raise AssertionError('a file without [project] raises ValueError')


@case('Every problem is listed')
def test_every_problem_is_listed():
    try:
        check_project('[project]\nname = "tea timer"\n[project.scripts]\ntea = "tea_timer.cli.main"\nok = "a:b"\n')
    except ValueError as e:
        assert str(e) == 'bad name; no version; bad script tea', str(e)
    else:
        raise AssertionError('three problems should raise ValueError')


@case('Script targets')
def test_script_targets():
    for target in ('m:f', 'pkg.mod:main'):
        check_project(f'[project]\nname = "x"\nversion = "1"\n[project.scripts]\nc = "{target}"\n')
    for target in (':f', 'm:', 'a:b:c', 'nothing'):
        try:
            check_project(f'[project]\nname = "x"\nversion = "1"\n[project.scripts]\nc = "{target}"\n')
        except ValueError:
            pass
        else:
            raise AssertionError('a bad script target raises ValueError')
