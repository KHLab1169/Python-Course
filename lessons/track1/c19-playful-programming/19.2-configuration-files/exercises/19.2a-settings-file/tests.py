"""Hidden tests for exercise 19.2a, "Settings file".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Prints the greeting from settings.ini')
def test_prints_the_greeting_from_settings_ini():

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
    assert os.path.exists("settings.ini"), "Put the settings after the marker line  # --- settings.ini ---"
    import configparser
    cfg = configparser.ConfigParser(); cfg.read("settings.ini")
    assert cfg.has_section("greeting"), "Use a [greeting] section in settings.ini"
    g = cfg["greeting"]
    lines = greetings(out, g.get("message", "?"), g.get("name", "?"))
    assert len(lines) == g.getint("repeat"), f"With repeat = {g.get('repeat')}, print the greeting {g.get('repeat')} times (printed {len(lines)})"


@case('Changing settings.ini changes the output, with no code changes')
def test_changing_settings_ini_changes_the_output_with_no():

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

    text = rerun(source=with_ini("[greeting]\nmessage = Ahoy\nname = Zebedee\nrepeat = 2\n"))
    lines = greetings(text, "Ahoy", "Zebedee")
    assert len(lines) == 2, f"With message = Ahoy, name = Zebedee and repeat = 2 the program should print 'Ahoy, Zebedee!' twice, but printed: {text.strip()[:150]!r}"
    assert "configparser" in code and "getint" in code or "int(" in code, "Read repeat as a number with config.getint(\"greeting\", \"repeat\")"
