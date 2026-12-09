"""Hidden tests for exercise A3.6a, "Replace print".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Counts words')
def test_counts_words():
    from pathlib import Path
    open('a.txt', 'w').write('one two three')
    assert count_words(Path('a.txt')) == 3, 'a.txt has 3 words'


@case('Missing file returns None')
def test_missing_file_returns_none():
    from pathlib import Path
    assert count_words(Path('missing.txt')) is None, 'A missing file should be logged and return None, not crash'


@case('Log file gets time, level and DEBUG lines')
def test_log_file_gets_time_level_and_debug_lines():
    import logging
    from pathlib import Path
    root = logging.getLogger()
    before = list(root.handlers)
    open('a.txt', 'w').write('x y')
    try:
        setup_logging('run.log')
        count_words(Path('a.txt'))
        count_words(Path('nope.txt'))
        for h in root.handlers:
            h.flush()
        text = open('run.log').read()
    finally:
        for h in list(root.handlers):
            if h not in before:
                root.removeHandler(h); h.close()
    assert 'DEBUG' in text, 'The log file should keep DEBUG messages'
    assert 'ERROR' in text, 'A missing file should be logged at ERROR level'
    import re
    assert re.search(r'\d{2}:\d{2}:\d{2}', text), 'Each log line should include the time'
