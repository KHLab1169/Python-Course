"""Hidden tests for exercise A3.Pc, "Options".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('--json prints valid JSON', setup="open('app.log', 'w').write('2026-10-31 09:00:01 INFO web: GET / 200\\n'\n'2026-10-31 09:00:02 ERROR db: timeout\\n'\n'### corrupted ###\\n'\n'2026-10-31 09:00:30 ERROR db: timeout\\n'\n'2026-10-31 09:01:05 WARNING cache: slow\\n'\n'\\n'\n'2026-10-31 10:15:00 ERROR auth: token expired\\n'\n'2026-10-31 10:15:09 INFO web: GET /a 200\\n')")
def test_json_prints_valid_json():
    import json
    _, p = capture(main, ['app.log', '--json'])
    data = json.loads(p)
    assert isinstance(data, dict), '--json should print one JSON object'
    flat = json.dumps(data)
    assert 'timeout' in flat, 'The JSON report should include the top errors'


@case('--level filters', setup="open('app.log', 'w').write('2026-10-31 09:00:01 INFO web: GET / 200\\n'\n'2026-10-31 09:00:02 ERROR db: timeout\\n'\n'### corrupted ###\\n'\n'2026-10-31 09:00:30 ERROR db: timeout\\n'\n'2026-10-31 09:01:05 WARNING cache: slow\\n'\n'\\n'\n'2026-10-31 10:15:00 ERROR auth: token expired\\n'\n'2026-10-31 10:15:09 INFO web: GET /a 200\\n')")
def test_level_filters():
    import json
    _, p = capture(main, ['app.log', '--json', '--level', 'ERROR'])
    data = json.loads(p)
    kept = data.get('lines_kept')
    assert kept == 3, '--level ERROR should keep only the 3 ERROR lines (lines_kept: 3)'


@case('--since filters', setup="open('app.log', 'w').write('2026-10-31 09:00:01 INFO web: GET / 200\\n'\n'2026-10-31 09:00:02 ERROR db: timeout\\n'\n'### corrupted ###\\n'\n'2026-10-31 09:00:30 ERROR db: timeout\\n'\n'2026-10-31 09:01:05 WARNING cache: slow\\n'\n'\\n'\n'2026-10-31 10:15:00 ERROR auth: token expired\\n'\n'2026-10-31 10:15:09 INFO web: GET /a 200\\n')")
def test_since_filters():
    import json
    _, p = capture(main, ['app.log', '--json', '--since', '2026-10-31T10:00'])
    data = json.loads(p)
    assert data.get('lines_kept') == 2, '--since 10:00 should keep only the 2 lines from 10:15'
    hours = list(data.get('error_rate_per_hour', {}))
    assert all('10:00' in h for h in hours), 'Only the 10:00 hour should remain'
