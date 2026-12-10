"""Hidden tests for exercise 19.3b, "Log to a file".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Messages go to app.log with time and level')
def test_messages_go_to_app_log_with_time_and_level():

    import os, re, glob
    logs = [f for f in glob.glob("*.log")]
    assert logs, "Send the messages to a file: logging.basicConfig(filename=\"app.log\", ...)"
    lines = [l for l in open(logs[0], encoding="utf-8").read().splitlines() if l.strip()]
    assert len(lines) >= 3, f"Log at least three messages (the file has {len(lines)} lines)"
    for l in lines:
        assert re.search(r"\d{1,2}:\d{2}:\d{2}", l), f"Each line should show the time: add %(asctime)s to format=. This line has none: {l!r}"
        assert re.search(r"DEBUG|INFO|WARNING|ERROR|CRITICAL", l), f"Each line should show the level: add %(levelname)s to format=. This line has none: {l!r}"
    levels = set(re.findall(r"DEBUG|INFO|WARNING|ERROR|CRITICAL", " ".join(lines)))
    assert len(levels) >= 2, "Log messages at two or more levels, such as INFO and WARNING"
