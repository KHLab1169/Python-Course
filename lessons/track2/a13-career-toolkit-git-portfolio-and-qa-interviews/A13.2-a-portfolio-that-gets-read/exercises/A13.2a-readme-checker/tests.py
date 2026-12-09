"""Hidden tests for exercise A13.2a, "README checker".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('A complete README scores 100')
def test_a_complete_readme_scores_100():
    r = readme_report('# shiftboard\n\nPlan shifts.\n\n## Install\n\n```bash\npip install shiftboard\n```\n\n## Usage\n\nRun it.\n\n## Running the tests\n\n```bash\npytest\n```\n')
    assert r == {'title': True, 'missing': [], 'code_blocks': 2, 'todos': 0, 'score': 100}, 'The complete example README should give title True, nothing missing, 2 code blocks, 0 TODOs and score 100'


@case('Missing sections, in install/usage/tests order')
def test_missing_sections_in_install_usage_tests_order():
    r = readme_report('# tool\n\n## Install\n\n```\npip install tool\n```\n')
    assert r['missing'] == ['usage', 'tests'], 'Without usage and test sections, missing should be ["usage", "tests"]'
    assert r['score'] == 60, '100 - 2 x 20 = 60'


@case('Usage also counts Example or Quick start headings')
def test_usage_also_counts_example_or_quick_start_heading():
    r = readme_report('# t\n\n## Installation\n\n### Quick start\n\n## Testing\n\n```\nx\n```\n')
    assert r['missing'] == [], 'Installation, Quick start and Testing cover all three sections'
    r2 = readme_report('# t\n\n## Install\n\n## Examples\n\n## Tests\n\n```\nx\n```\n')
    assert r2['missing'] == [], 'An Examples heading counts as usage'


@case('Title must be the first non-empty line, as an H1')
def test_title_must_be_the_first_non_empty_line_as_an_h1():
    assert readme_report('\n\n# Good title\n## Install\n## Usage\n## Tests\n```\n```\n')['title'] is True, 'Blank lines before the H1 are fine'
    r = readme_report('Some intro\n# Late title\n## Install\n## Usage\n## Tests\n```\n```\n')
    assert r['title'] is False and r['score'] == 80, 'A title that is not the first line does not count: score 80'
    assert readme_report('## Install\n## Usage\n## Tests\n```\n```\n')['title'] is False, 'A ## heading is not a title'


@case('Headings inside code blocks do not count')
def test_headings_inside_code_blocks_do_not_count():
    r = readme_report('# t\n\n```markdown\n## Install\n## Usage\n## Tests\n```\n')
    assert r['missing'] == ['install', 'usage', 'tests'], 'The headings are inside a fenced code block, so all three sections are still missing'
    assert r['code_blocks'] == 1


@case('TODOs and no code blocks')
def test_todos_and_no_code_blocks():
    r = readme_report('# t\n## Install\nTODO\n## Usage\nTODO: write\n## Tests\n')
    assert r['todos'] == 2 and r['code_blocks'] == 0, 'Two TODO lines and no fenced blocks'
    assert r['score'] == 80, '100 - 10 (no code block) - 2 x 5 (TODOs) = 80'


@case('The score never goes below 0')
def test_the_score_never_goes_below_0():
    r = readme_report('\n'.join(['TODO'] * 30))
    assert r['score'] == 0, 'With 30 TODOs and nothing else the score is clamped at 0'
