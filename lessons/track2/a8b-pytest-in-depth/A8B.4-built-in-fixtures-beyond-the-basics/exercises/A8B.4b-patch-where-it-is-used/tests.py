"""Hidden tests for exercise A8B.4b, "Patch where it is used".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('A message from the list', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_a_message_from_the_list():
    import pathlib, re
    parts = re.split(r"(?m)^#\s*-{2,}\s*([\w./-]+)\s*-{2,}\s*$", code)
    if "motd.py" in parts[1::2]:
        pathlib.Path("motd.py").write_text(parts[parts.index("motd.py") + 1], encoding="utf-8")
    assert pathlib.Path("motd.py").exists(), "Put the code in motd.py, after the line  # --- motd.py ---"
    import motd

    seen = {motd.today_message() for _ in range(50)}
    assert seen <= set(motd.MESSAGES), f"today_message() should return one of MESSAGES, but it returned {seen - set(motd.MESSAGES)}"


@case('The chooser is a parameter', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_the_chooser_is_a_parameter():
    import pathlib, re
    parts = re.split(r"(?m)^#\s*-{2,}\s*([\w./-]+)\s*-{2,}\s*$", code)
    if "motd.py" in parts[1::2]:
        pathlib.Path("motd.py").write_text(parts[parts.index("motd.py") + 1], encoding="utf-8")
    assert pathlib.Path("motd.py").exists(), "Put the code in motd.py, after the line  # --- motd.py ---"
    import motd

    got = motd.today_message(pick=lambda items: "my own pick")
    assert got == "my own pick", f"today_message(pick=...) should return what the given chooser returns, but it returned {got!r}"
    got = motd.today_message(pick=lambda items: list(items))
    assert got == list(motd.MESSAGES), f"today_message should give the chooser all of MESSAGES, but it gave {got!r}"


@case('Patched where it is used', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_patched_where_it_is_used():
    import pathlib, re
    parts = re.split(r"(?m)^#\s*-{2,}\s*([\w./-]+)\s*-{2,}\s*$", code)
    if "motd.py" in parts[1::2]:
        pathlib.Path("motd.py").write_text(parts[parts.index("motd.py") + 1], encoding="utf-8")
    assert pathlib.Path("motd.py").exists(), "Put the code in motd.py, after the line  # --- motd.py ---"
    import motd

    assert hasattr(motd, "choice"), "motd has no name choice: it should say from random import choice"
    motd.choice = lambda items: "patched"
    got = motd.today_message()
    assert got == "patched", f"after motd.choice was replaced, today_message() should use the replacement, but it returned {got!r}: look choice up inside the function"


@case('The old function warns', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_the_old_function_warns():
    import pathlib, re
    parts = re.split(r"(?m)^#\s*-{2,}\s*([\w./-]+)\s*-{2,}\s*$", code)
    if "motd.py" in parts[1::2]:
        pathlib.Path("motd.py").write_text(parts[parts.index("motd.py") + 1], encoding="utf-8")
    assert pathlib.Path("motd.py").exists(), "Put the code in motd.py, after the line  # --- motd.py ---"
    import motd

    import warnings
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        got = motd.message_for_today()
    assert got in motd.MESSAGES, f"message_for_today() should return a message from MESSAGES, but it returned {got!r}"
    messages = [str(w.message) for w in caught if issubclass(w.category, DeprecationWarning)]
    assert messages, "message_for_today() should warn with a DeprecationWarning, but it didn't"
    assert "today_message" in messages[0], f"the warning should say to use today_message, but it says {messages[0]!r}"
