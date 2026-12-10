"""Hidden tests for exercise A3.Pb, "Report".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Top errors', setup="open('app.log', 'w').write('2026-10-31 09:00:01 INFO web: GET / 200\\n'\n'2026-10-31 09:00:02 ERROR db: timeout\\n'\n'### corrupted ###\\n'\n'2026-10-31 09:00:30 ERROR db: timeout\\n'\n'2026-10-31 09:01:05 WARNING cache: slow\\n'\n'\\n'\n'2026-10-31 10:15:00 ERROR auth: token expired\\n'\n'2026-10-31 10:15:09 INFO web: GET /a 200\\n')")
def test_top_errors():
    r = analyze('app.log')
    top = [tuple(x) if not isinstance(x, dict) else (x.get('message'), x.get('count')) for x in r['top_errors']]
    assert top[0][1] == 2 and 'timeout' in top[0][0], 'The most common error is db: timeout, seen 2 times'


@case('Error rate per hour', setup="open('app.log', 'w').write('2026-10-31 09:00:01 INFO web: GET / 200\\n'\n'2026-10-31 09:00:02 ERROR db: timeout\\n'\n'### corrupted ###\\n'\n'2026-10-31 09:00:30 ERROR db: timeout\\n'\n'2026-10-31 09:01:05 WARNING cache: slow\\n'\n'\\n'\n'2026-10-31 10:15:00 ERROR auth: token expired\\n'\n'2026-10-31 10:15:09 INFO web: GET /a 200\\n')")
def test_error_rate_per_hour():
    r = analyze('app.log')
    rates = r['error_rate_per_hour']
    k9 = [k for k in rates if '09' in k.split()[-1][:2] or k.endswith('09:00')]
    k10 = [k for k in rates if k.endswith('10:00')]
    assert k9 and abs(rates[k9[0]] - 0.5) < 1e-6, 'Hour 09:00 has 2 errors out of 4 lines: rate 0.5'
    assert k10 and abs(rates[k10[0]] - 0.5) < 1e-6, 'Hour 10:00 has 1 error out of 2 lines: rate 0.5'


@case('Busiest minute and malformed', setup="open('app.log', 'w').write('2026-10-31 09:00:01 INFO web: GET / 200\\n'\n'2026-10-31 09:00:02 ERROR db: timeout\\n'\n'### corrupted ###\\n'\n'2026-10-31 09:00:30 ERROR db: timeout\\n'\n'2026-10-31 09:01:05 WARNING cache: slow\\n'\n'\\n'\n'2026-10-31 10:15:00 ERROR auth: token expired\\n'\n'2026-10-31 10:15:09 INFO web: GET /a 200\\n')")
def test_busiest_minute_and_malformed():
    r = analyze('app.log')
    bm = r['busiest_minute']
    minute = bm[0] if not isinstance(bm, dict) else bm.get('minute')
    assert '09:00' in minute, 'The busiest minute is 2026-10-31 09:00 with 3 lines'
    assert r['malformed'] == 1, 'One malformed line'
