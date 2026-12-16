"""Hidden tests for exercise A15B.2a, "An audit gate with recorded exceptions".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Advisories need an exception', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_advisories_need_an_exception():
    def find(name, module):
        import importlib.util, pathlib, sys
        if name in ns:
            return ns[name]
        files = [p for p in pathlib.Path(".").rglob("*.py") if not p.name.startswith(("test_", "conftest"))]
        for path in sorted(files, key=lambda p: p.stem != module and p.parent.name != module):
            parts = path.with_suffix("").parts
            if parts[-1] == "__init__":
                parts = parts[:-1]
            for start in range(len(parts)):
                sys.path.insert(0, str(pathlib.Path(*path.parts[:start]).resolve()))
                try:
                    found = importlib.import_module(".".join(parts[start:]))
                except ImportError:
                    continue
                if hasattr(found, name):
                    return getattr(found, name)
        raise AssertionError(f"Define {name} in {module}.py (the task names it)")

    from datetime import date
    def advisory(id_, *aliases):
        return {"id": id_, "aliases": list(aliases), "fix_versions": []}
    def report(*vulns):
        return {"dependencies": [{"name": "flask", "version": "3.1.0", "vulns": list(vulns)}, {"name": "click", "version": "8.1.8", "vulns": []}]}
    def ignore(id_, reason="We don't use it.", expires="2027-03-31"):
        return {"id": id_, "reason": reason, "expires": expires}
    A, B = advisory("PYSEC-1", "GHSA-aaaa", "CVE-2026-1"), advisory("PYSEC-2", "CVE-2026-2")
    TODAY = date(2027, 1, 15)

    problems = find("problems", "audit_gate")
    got = problems(report(), [], TODAY)
    assert list(got) == [], f"a report without advisories has no problems, but problems returned {got!r}"
    got = problems(report(A, B), [], TODAY)
    assert len(got) == 2, f"two advisories without an exception are two problems, but problems returned {got!r}"
    got = problems(report(A, A), [], TODAY)
    assert len(got) == 1, f"pip-audit listed the same advisory twice: that's one problem, but problems returned {got!r}"


@case('An id or an alias covers it', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_an_id_or_an_alias_covers_it():
    def find(name, module):
        import importlib.util, pathlib, sys
        if name in ns:
            return ns[name]
        files = [p for p in pathlib.Path(".").rglob("*.py") if not p.name.startswith(("test_", "conftest"))]
        for path in sorted(files, key=lambda p: p.stem != module and p.parent.name != module):
            parts = path.with_suffix("").parts
            if parts[-1] == "__init__":
                parts = parts[:-1]
            for start in range(len(parts)):
                sys.path.insert(0, str(pathlib.Path(*path.parts[:start]).resolve()))
                try:
                    found = importlib.import_module(".".join(parts[start:]))
                except ImportError:
                    continue
                if hasattr(found, name):
                    return getattr(found, name)
        raise AssertionError(f"Define {name} in {module}.py (the task names it)")

    from datetime import date
    def advisory(id_, *aliases):
        return {"id": id_, "aliases": list(aliases), "fix_versions": []}
    def report(*vulns):
        return {"dependencies": [{"name": "flask", "version": "3.1.0", "vulns": list(vulns)}, {"name": "click", "version": "8.1.8", "vulns": []}]}
    def ignore(id_, reason="We don't use it.", expires="2027-03-31"):
        return {"id": id_, "reason": reason, "expires": expires}
    A, B = advisory("PYSEC-1", "GHSA-aaaa", "CVE-2026-1"), advisory("PYSEC-2", "CVE-2026-2")
    TODAY = date(2027, 1, 15)

    problems = find("problems", "audit_gate")
    for id_ in ("PYSEC-1", "GHSA-aaaa", "CVE-2026-1"):
        got = problems(report(A), [ignore(id_)], TODAY)
        assert list(got) == [], f"the exception {id_} covers the advisory PYSEC-1 (aliases GHSA-aaaa and CVE-2026-1), but problems returned {got!r}"
    got = problems(report(A, B), [ignore("CVE-2026-2")], TODAY)
    assert len(got) == 1, f"only PYSEC-2 has an exception, so PYSEC-1 is one problem, but problems returned {got!r}"


@case('Exceptions expire and need a reason', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_exceptions_expire_and_need_a_reason():
    def find(name, module):
        import importlib.util, pathlib, sys
        if name in ns:
            return ns[name]
        files = [p for p in pathlib.Path(".").rglob("*.py") if not p.name.startswith(("test_", "conftest"))]
        for path in sorted(files, key=lambda p: p.stem != module and p.parent.name != module):
            parts = path.with_suffix("").parts
            if parts[-1] == "__init__":
                parts = parts[:-1]
            for start in range(len(parts)):
                sys.path.insert(0, str(pathlib.Path(*path.parts[:start]).resolve()))
                try:
                    found = importlib.import_module(".".join(parts[start:]))
                except ImportError:
                    continue
                if hasattr(found, name):
                    return getattr(found, name)
        raise AssertionError(f"Define {name} in {module}.py (the task names it)")

    from datetime import date
    def advisory(id_, *aliases):
        return {"id": id_, "aliases": list(aliases), "fix_versions": []}
    def report(*vulns):
        return {"dependencies": [{"name": "flask", "version": "3.1.0", "vulns": list(vulns)}, {"name": "click", "version": "8.1.8", "vulns": []}]}
    def ignore(id_, reason="We don't use it.", expires="2027-03-31"):
        return {"id": id_, "reason": reason, "expires": expires}
    A, B = advisory("PYSEC-1", "GHSA-aaaa", "CVE-2026-1"), advisory("PYSEC-2", "CVE-2026-2")
    TODAY = date(2027, 1, 15)

    problems = find("problems", "audit_gate")
    got = problems(report(A), [ignore("PYSEC-1", expires="2027-01-14")], TODAY)
    assert got, "an exception that expired on 2027-01-14 is a problem on 2027-01-15, but problems found none"
    assert any("PYSEC-1" in line for line in got), f"the line about an expired exception should name it (PYSEC-1): {got!r}"
    got = problems(report(A), [ignore("PYSEC-1", expires="2027-01-16")], TODAY)
    assert list(got) == [], f"an exception until 2027-01-16 still holds on 2027-01-15, but problems returned {got!r}"
    got = problems(report(A), [ignore("PYSEC-1", reason="")], TODAY)
    assert got, "an exception with an empty reason is a problem, but problems found none"


@case('Unused exceptions must go', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_unused_exceptions_must_go():
    def find(name, module):
        import importlib.util, pathlib, sys
        if name in ns:
            return ns[name]
        files = [p for p in pathlib.Path(".").rglob("*.py") if not p.name.startswith(("test_", "conftest"))]
        for path in sorted(files, key=lambda p: p.stem != module and p.parent.name != module):
            parts = path.with_suffix("").parts
            if parts[-1] == "__init__":
                parts = parts[:-1]
            for start in range(len(parts)):
                sys.path.insert(0, str(pathlib.Path(*path.parts[:start]).resolve()))
                try:
                    found = importlib.import_module(".".join(parts[start:]))
                except ImportError:
                    continue
                if hasattr(found, name):
                    return getattr(found, name)
        raise AssertionError(f"Define {name} in {module}.py (the task names it)")

    from datetime import date
    def advisory(id_, *aliases):
        return {"id": id_, "aliases": list(aliases), "fix_versions": []}
    def report(*vulns):
        return {"dependencies": [{"name": "flask", "version": "3.1.0", "vulns": list(vulns)}, {"name": "click", "version": "8.1.8", "vulns": []}]}
    def ignore(id_, reason="We don't use it.", expires="2027-03-31"):
        return {"id": id_, "reason": reason, "expires": expires}
    A, B = advisory("PYSEC-1", "GHSA-aaaa", "CVE-2026-1"), advisory("PYSEC-2", "CVE-2026-2")
    TODAY = date(2027, 1, 15)

    problems = find("problems", "audit_gate")
    got = problems(report(A), [ignore("PYSEC-1"), ignore("PYSEC-9")], TODAY)
    assert len(got) == 1, f"the exception PYSEC-9 matches nothing in the report, which is one problem, but problems returned {got!r}"
    assert "PYSEC-9" in got[0], f"the line about an unused exception should name it (PYSEC-9): {got!r}"


@case('The exit code', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_the_exit_code():
    def find(name, module):
        import importlib.util, pathlib, sys
        if name in ns:
            return ns[name]
        files = [p for p in pathlib.Path(".").rglob("*.py") if not p.name.startswith(("test_", "conftest"))]
        for path in sorted(files, key=lambda p: p.stem != module and p.parent.name != module):
            parts = path.with_suffix("").parts
            if parts[-1] == "__init__":
                parts = parts[:-1]
            for start in range(len(parts)):
                sys.path.insert(0, str(pathlib.Path(*path.parts[:start]).resolve()))
                try:
                    found = importlib.import_module(".".join(parts[start:]))
                except ImportError:
                    continue
                if hasattr(found, name):
                    return getattr(found, name)
        raise AssertionError(f"Define {name} in {module}.py (the task names it)")

    from datetime import date
    def advisory(id_, *aliases):
        return {"id": id_, "aliases": list(aliases), "fix_versions": []}
    def report(*vulns):
        return {"dependencies": [{"name": "flask", "version": "3.1.0", "vulns": list(vulns)}, {"name": "click", "version": "8.1.8", "vulns": []}]}
    def ignore(id_, reason="We don't use it.", expires="2027-03-31"):
        return {"id": id_, "reason": reason, "expires": expires}
    A, B = advisory("PYSEC-1", "GHSA-aaaa", "CVE-2026-1"), advisory("PYSEC-2", "CVE-2026-2")
    TODAY = date(2027, 1, 15)

    def section(name):
        """The text of one file of the answer."""
        import re
        parts = re.split(r"(?m)^#\s*-{2,}\s*([\w./-]+)\s*-{2,}\s*$", code)
        return dict(zip(parts[1::2], parts[2::2])).get(name, code)

    import contextlib, io, json, pathlib
    source = section("audit_gate.py")
    def gate(found, ignores):
        pathlib.Path("audit.json").write_text(json.dumps(found))
        pathlib.Path("ignores.json").write_text(json.dumps(ignores))
        printed, status = io.StringIO(), 0
        with contextlib.redirect_stdout(printed):
            try:
                exec(compile(source, "audit_gate.py", "exec"), {"__name__": "__main__"})
            except SystemExit as stop:
                status = stop.code or 0
        return status, printed.getvalue()
    status, text = gate(report(A), [ignore("PYSEC-1", expires="2999-12-31")])
    assert status == 0, f"with every advisory covered, audit_gate.py should exit with 0, but it exited with {status!r}"
    assert "audit gate: ok" in text, f"with no problems it should print 'audit gate: ok', but it printed {text!r}"
    status, text = gate(report(A, B), [])
    assert status == 1, f"with two advisories and no exceptions, audit_gate.py should exit with 1, but it exited with {status!r}"
    assert len(text.strip().splitlines()) >= 2, f"it should print one line for each of the two problems, but it printed {text!r}"
    assert "audit gate: ok" not in text, "it printed 'audit gate: ok' although there are problems"
