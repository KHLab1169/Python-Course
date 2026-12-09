"""Hidden tests for exercise 19.2b, "Defaults".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('No settings.ini: uses the defaults')
def test_no_settings_ini_uses_the_defaults():

    import re
    def sections(src):
        marks = list(re.finditer(r"^#\s*-{2,}\s*([\w./-]+)\s*-{2,}\s*$", src, re.M))
        return {m.group(1): src[m.end():(marks[i + 1].start() if i + 1 < len(marks) else len(src))] for i, m in enumerate(marks)}
    def with_ini(ini_text):
        """The learner's code with settings.ini replaced (or removed when ini_text is None)."""
        parts = sections(code)
        py = [n for n in parts if n.endswith(".py")]
        body = "".join(f"# --- {n} ---\n{t.lstrip(chr(10))}\n" for n, t in parts.items() if n != "settings.ini" and n in py)
        if ini_text is not None:
            body = "# --- settings.ini ---\n" + ini_text + "\n" + body
        return body if py else code
    def greetings(text, *words):
        return [l for l in text.splitlines() if all(w in l for w in words)]

    import os
    text = rerun(source=with_ini(None))
    lines = [l for l in text.splitlines() if "," in l and "!" in l]
    assert lines, f"With no settings.ini, print the default greeting (such as 'Hello, world!'), but the program printed: {text.strip()[:150]!r}"


@case('A partial settings.ini keeps the other defaults')
def test_a_partial_settings_ini_keeps_the_other_defaults():

    import re
    def sections(src):
        marks = list(re.finditer(r"^#\s*-{2,}\s*([\w./-]+)\s*-{2,}\s*$", src, re.M))
        return {m.group(1): src[m.end():(marks[i + 1].start() if i + 1 < len(marks) else len(src))] for i, m in enumerate(marks)}
    def with_ini(ini_text):
        """The learner's code with settings.ini replaced (or removed when ini_text is None)."""
        parts = sections(code)
        py = [n for n in parts if n.endswith(".py")]
        body = "".join(f"# --- {n} ---\n{t.lstrip(chr(10))}\n" for n, t in parts.items() if n != "settings.ini" and n in py)
        if ini_text is not None:
            body = "# --- settings.ini ---\n" + ini_text + "\n" + body
        return body if py else code
    def greetings(text, *words):
        return [l for l in text.splitlines() if all(w in l for w in words)]

    text = rerun(source=with_ini("[greeting]\nname = Grace\nrepeat = 2\n"))
    lines = greetings(text, "Grace")
    assert len(lines) == 2, f"With only name = Grace and repeat = 2, greet Grace twice using the default message; the program printed: {text.strip()[:150]!r}"
    default_msg = lines[0].split(",")[0].strip()
    assert default_msg, "Keep the default message when settings.ini does not set one"


@case('A full settings.ini is used')
def test_a_full_settings_ini_is_used():

    import re
    def sections(src):
        marks = list(re.finditer(r"^#\s*-{2,}\s*([\w./-]+)\s*-{2,}\s*$", src, re.M))
        return {m.group(1): src[m.end():(marks[i + 1].start() if i + 1 < len(marks) else len(src))] for i, m in enumerate(marks)}
    def with_ini(ini_text):
        """The learner's code with settings.ini replaced (or removed when ini_text is None)."""
        parts = sections(code)
        py = [n for n in parts if n.endswith(".py")]
        body = "".join(f"# --- {n} ---\n{t.lstrip(chr(10))}\n" for n, t in parts.items() if n != "settings.ini" and n in py)
        if ini_text is not None:
            body = "# --- settings.ini ---\n" + ini_text + "\n" + body
        return body if py else code
    def greetings(text, *words):
        return [l for l in text.splitlines() if all(w in l for w in words)]

    text = rerun(source=with_ini("[greeting]\nmessage = Ahoy\nname = Zed\nrepeat = 3\n"))
    assert len(greetings(text, "Ahoy", "Zed")) == 3, f"With message = Ahoy, name = Zed and repeat = 3, print 'Ahoy, Zed!' three times; the program printed: {text.strip()[:150]!r}"


@case('repeat = lots gets a message and repeats once')
def test_repeat_lots_gets_a_message_and_repeats_once():

    import re
    def sections(src):
        marks = list(re.finditer(r"^#\s*-{2,}\s*([\w./-]+)\s*-{2,}\s*$", src, re.M))
        return {m.group(1): src[m.end():(marks[i + 1].start() if i + 1 < len(marks) else len(src))] for i, m in enumerate(marks)}
    def with_ini(ini_text):
        """The learner's code with settings.ini replaced (or removed when ini_text is None)."""
        parts = sections(code)
        py = [n for n in parts if n.endswith(".py")]
        body = "".join(f"# --- {n} ---\n{t.lstrip(chr(10))}\n" for n, t in parts.items() if n != "settings.ini" and n in py)
        if ini_text is not None:
            body = "# --- settings.ini ---\n" + ini_text + "\n" + body
        return body if py else code
    def greetings(text, *words):
        return [l for l in text.splitlines() if all(w in l for w in words)]

    try:
        text = rerun(source=with_ini("[greeting]\nmessage = Hi\nrepeat = lots\n"))
    except ValueError:
        raise AssertionError("repeat = lots crashed the program with ValueError. Catch it, say so, and use 1")
    assert len(greetings(text, "Hi")) == 1, f"With repeat = lots, greet once; the program printed: {text.strip()[:150]!r}"
