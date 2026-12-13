"""Hidden tests for exercise 10.7b, "Quick statistics".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Mean')
def test_mean():
    import statistics
    s = ns.get('scores', [72, 85, 90, 85, 64, 85, 90, 78])
    import re
    nums = [float(x) for x in re.findall(r'-?\d+(?:\.\d+)?', out.replace(',', ''))]
    assert any(abs(n - statistics.mean(s)) < 0.01 for n in nums), 'Print the mean of the scores'


@case('Median and mode')
def test_median_and_mode():
    import statistics
    s = ns.get('scores', [72, 85, 90, 85, 64, 85, 90, 78])
    import re
    # Leave out the "most common score" line: with these scores it also prints 85, the median and
    # the mode, so on its own it would look like both had been printed.
    shown = '\n'.join(l for l in out.splitlines() if 'common' not in l.lower())
    nums = [float(x) for x in re.findall(r'-?\d+(?:\.\d+)?', shown.replace(',', ''))]
    md = statistics.median(s)
    mo = statistics.mode(s)
    found_md = sum(1 for n in nums if abs(n - md) < 0.01)
    found_mo = sum(1 for n in nums if abs(n - mo) < 0.01)
    enough = found_md >= 2 if md == mo else (found_md >= 1 and found_mo >= 1)
    assert enough, 'Print the median and the mode (statistics.median and statistics.mode), each on its own line'


@case('Uses Counter')
def test_uses_counter():
    from collections import Counter
    import sys
    assert 'Counter' in ns or any(getattr(v, '__name__', '') == 'collections' for v in ns.values()), 'Use collections.Counter to find the most common score'
