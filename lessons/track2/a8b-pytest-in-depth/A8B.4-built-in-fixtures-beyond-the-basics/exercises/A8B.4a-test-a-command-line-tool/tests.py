"""Hidden tests for exercise A8B.4a, "Test a command-line tool".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Keeps the first of each line', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_keeps_the_first_of_each_line():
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

    import contextlib, io, logging, pathlib, sys

    def run(text, *args):
        """main(["a.txt", *args]) with that text in a.txt: (exit code, output, errors, log records)."""
        pathlib.Path("a.txt").write_text(text, encoding="utf-8")
        return call("a.txt", *args)

    def call(*args):
        main = find("main", "dedupe")
        records, output, errors = [], io.StringIO(), io.StringIO()
        handler = logging.Handler()
        handler.emit = records.append
        logging.getLogger().addHandler(handler)
        logging.getLogger().setLevel(logging.INFO)
        try:
            with contextlib.redirect_stdout(output), contextlib.redirect_stderr(errors):
                status = main(list(args))
        except SystemExit as stop:
            status = stop.code
        return status, output.getvalue(), errors.getvalue(), records

    status, output, errors, _ = run("tea\ncake\ntea\nTea\n")
    assert output.split("\n") == ["tea", "cake", "Tea", ""], f"for the lines tea, cake, tea, Tea it should print tea, cake, Tea, but it printed {output!r}"
    assert status == 0, f"main should return 0 on success, but it gave {status!r}"


@case('Ignores case', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_ignores_case():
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

    import contextlib, io, logging, pathlib, sys

    def run(text, *args):
        """main(["a.txt", *args]) with that text in a.txt: (exit code, output, errors, log records)."""
        pathlib.Path("a.txt").write_text(text, encoding="utf-8")
        return call("a.txt", *args)

    def call(*args):
        main = find("main", "dedupe")
        records, output, errors = [], io.StringIO(), io.StringIO()
        handler = logging.Handler()
        handler.emit = records.append
        logging.getLogger().addHandler(handler)
        logging.getLogger().setLevel(logging.INFO)
        try:
            with contextlib.redirect_stdout(output), contextlib.redirect_stderr(errors):
                status = main(list(args))
        except SystemExit as stop:
            status = stop.code
        return status, output.getvalue(), errors.getvalue(), records

    status, output, errors, _ = run("Tea\ntea\ncake\nTEA\n", "--ignore-case")
    assert output.split("\n") == ["Tea", "cake", ""], f"with --ignore-case the lines Tea, tea, cake, TEA should become Tea, cake, but it printed {output!r}"


@case('A missing file', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_a_missing_file():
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

    import contextlib, io, logging, pathlib, sys

    def run(text, *args):
        """main(["a.txt", *args]) with that text in a.txt: (exit code, output, errors, log records)."""
        pathlib.Path("a.txt").write_text(text, encoding="utf-8")
        return call("a.txt", *args)

    def call(*args):
        main = find("main", "dedupe")
        records, output, errors = [], io.StringIO(), io.StringIO()
        handler = logging.Handler()
        handler.emit = records.append
        logging.getLogger().addHandler(handler)
        logging.getLogger().setLevel(logging.INFO)
        try:
            with contextlib.redirect_stdout(output), contextlib.redirect_stderr(errors):
                status = main(list(args))
        except SystemExit as stop:
            status = stop.code
        return status, output.getvalue(), errors.getvalue(), records

    status, output, errors, _ = call("nope.txt")
    assert status == 1, f"a missing file should give exit code 1, but it gave {status!r}"
    assert errors.strip(), "a missing file should give a message on stderr, but there was none"
    assert output == "", f"a missing file should print nothing on stdout, but it printed {output!r}"


@case('Wrong arguments', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_wrong_arguments():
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

    import contextlib, io, logging, pathlib, sys

    def run(text, *args):
        """main(["a.txt", *args]) with that text in a.txt: (exit code, output, errors, log records)."""
        pathlib.Path("a.txt").write_text(text, encoding="utf-8")
        return call("a.txt", *args)

    def call(*args):
        main = find("main", "dedupe")
        records, output, errors = [], io.StringIO(), io.StringIO()
        handler = logging.Handler()
        handler.emit = records.append
        logging.getLogger().addHandler(handler)
        logging.getLogger().setLevel(logging.INFO)
        try:
            with contextlib.redirect_stdout(output), contextlib.redirect_stderr(errors):
                status = main(list(args))
        except SystemExit as stop:
            status = stop.code
        return status, output.getvalue(), errors.getvalue(), records

    for args in ([], ["a.txt", "--no-such-option"]):
        status, output, errors, _ = call(*args)
        assert status == 2, f"main({args}) has wrong arguments, so the exit code should be 2, but it was {status!r}"
        assert "usage" in errors.lower(), f"main({args}) should show the usage on stderr, but stderr had {errors!r}"


@case('Logs', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_logs():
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

    import contextlib, io, logging, pathlib, sys

    def run(text, *args):
        """main(["a.txt", *args]) with that text in a.txt: (exit code, output, errors, log records)."""
        pathlib.Path("a.txt").write_text(text, encoding="utf-8")
        return call("a.txt", *args)

    def call(*args):
        main = find("main", "dedupe")
        records, output, errors = [], io.StringIO(), io.StringIO()
        handler = logging.Handler()
        handler.emit = records.append
        logging.getLogger().addHandler(handler)
        logging.getLogger().setLevel(logging.INFO)
        try:
            with contextlib.redirect_stdout(output), contextlib.redirect_stderr(errors):
                status = main(list(args))
        except SystemExit as stop:
            status = stop.code
        return status, output.getvalue(), errors.getvalue(), records

    _, _, _, records = run("tea\ncake\ntea\ntea\ntea\ncake\n")
    infos = [r.getMessage() for r in records if r.levelno == logging.INFO]
    assert any("4" in message for message in infos), f"4 duplicates were removed, so an INFO log record should say 4, but the INFO records were {infos}"
    _, output, _, records = run("")
    assert any(r.levelno == logging.WARNING for r in records), "an empty file should log a WARNING, but there was none"
