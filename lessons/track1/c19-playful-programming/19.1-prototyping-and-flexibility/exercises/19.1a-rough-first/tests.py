"""Hidden tests for exercise 19.1a, "Rough first".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('add, list and quit work', stdin='add\nBuy tea\nadd\nCall Grace\nlist\nquit\n')
def test_add_list_and_quit_work():

    assert "Buy tea" in out and "Call Grace" in out, "After adding Buy tea and Call Grace, the list command should print both"
    assert out.rfind("Buy tea") > out.find("Call Grace") or out.count("Buy tea") >= 1, "list should print the items"


@case('Under 20 lines of code', stdin='quit\n')
def test_under_20_lines_of_code():

    lines = [l for l in code.splitlines() if l.strip() and not l.strip().startswith("#")]
    assert len(lines) < 20, f"Keep the first version under 20 lines of code (comments and blank lines do not count); it has {len(lines)}"


@case('Three improvements listed as comments', stdin='quit\n')
def test_three_improvements_listed_as_comments():

    import re
    notes = [l for l in code.splitlines() if l.strip().startswith("#") and len(re.findall(r"[A-Za-z]+", l)) >= 4]
    assert len(notes) >= 3, "Write three things you would improve as comments, such as  # 1. Save the list to a file"
