"""Hidden tests for exercise 19.3a, "Log instead of print".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Uses logging at suitable levels instead of print')
def test_uses_logging_at_suitable_levels_instead_of_print():

    import re
    levels = set(re.findall(r"\.(debug|info|warning|error|critical|exception)\s*\(", code))
    assert "logging" in code, "Import logging and set it up with logging.basicConfig(...)"
    assert len(levels) >= 2, f"Use at least two different levels, such as log.info for normal progress and log.warning for problems (found: {', '.join(sorted(levels)) or 'none'})"
    prints = [l for l in code.splitlines() if re.match(r"\s*print\s*\(", l)]
    assert len(prints) <= 1, "Replace the print() calls with logging calls (a final print of the result is fine)"
    assert re.search(r"(DEBUG|INFO|WARNING|ERROR|CRITICAL)", out), "Run the program so some log messages appear (logging.basicConfig(level=logging.INFO, ...) shows INFO and above)"
