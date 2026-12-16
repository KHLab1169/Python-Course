"""Hidden tests for exercise A5.Pa, "Package it".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('The command points at a function', static=True)
def test_the_command_points_at_a_function():
    import contextlib, importlib, importlib.metadata, io, pathlib, re, sys, tomllib

    parts = re.split(r"(?m)^#\s*-{2,}\s*([\w./-]+)\s*-{2,}\s*$", code)
    files = {name: text.lstrip("\n") for name, text in zip(parts[1::2], parts[2::2])}
    for name, text in files.items():
        pathlib.Path(name).parent.mkdir(parents=True, exist_ok=True)
        pathlib.Path(name).write_text(text, encoding="utf-8")

    def command(name):
        """The function that [project.scripts] gives for a command."""
        assert "pyproject.toml" in files, "Add a section for your pyproject.toml, starting with the line  # --- pyproject.toml ---"
        scripts = tomllib.loads(files["pyproject.toml"]).get("project", {}).get("scripts", {})
        assert name in scripts, f"[project.scripts] in pyproject.toml should have a command called {name}, but it has {sorted(scripts)}"
        module, _, function = scripts[name].partition(":")
        assert function, f"the {name} entry should look like package.module:function, but it is {scripts[name]!r}"
        real = importlib.metadata.version
        def version(package):  # your package isn't installed here
            try:
                return real(package)
            except importlib.metadata.PackageNotFoundError:
                return "0.1.0"
        importlib.metadata.version = version
        sys.path[:0] = [str(pathlib.Path("src").resolve()), str(pathlib.Path(".").resolve())]
        try:
            found = getattr(importlib.import_module(module.strip()), function.strip(), None)
        except ModuleNotFoundError as error:
            raise AssertionError(f"the {name} entry is {scripts[name]!r}, but importing {module} failed: {error}") from None
        assert callable(found), f"the {name} entry is {scripts[name]!r}, but {module} has no function called {function}"
        return found

    def call(name, *args):
        """Run the command as the shell would: (exit code, everything printed)."""
        function, old, printed = command(name), sys.argv, io.StringIO()
        sys.argv = [name, *args]
        try:
            with contextlib.redirect_stdout(printed), contextlib.redirect_stderr(printed):
                result = function()
        except SystemExit as stop:
            result = stop.code
        finally:
            sys.argv = old
        if isinstance(result, str):
            printed.write(result)
            result = 1
        return int(result or 0), printed.getvalue()

    command("logtool")


@case('Summarises a log', static=True)
def test_summarises_a_log():
    import contextlib, importlib, importlib.metadata, io, pathlib, re, sys, tomllib

    parts = re.split(r"(?m)^#\s*-{2,}\s*([\w./-]+)\s*-{2,}\s*$", code)
    files = {name: text.lstrip("\n") for name, text in zip(parts[1::2], parts[2::2])}
    for name, text in files.items():
        pathlib.Path(name).parent.mkdir(parents=True, exist_ok=True)
        pathlib.Path(name).write_text(text, encoding="utf-8")

    def command(name):
        """The function that [project.scripts] gives for a command."""
        assert "pyproject.toml" in files, "Add a section for your pyproject.toml, starting with the line  # --- pyproject.toml ---"
        scripts = tomllib.loads(files["pyproject.toml"]).get("project", {}).get("scripts", {})
        assert name in scripts, f"[project.scripts] in pyproject.toml should have a command called {name}, but it has {sorted(scripts)}"
        module, _, function = scripts[name].partition(":")
        assert function, f"the {name} entry should look like package.module:function, but it is {scripts[name]!r}"
        real = importlib.metadata.version
        def version(package):  # your package isn't installed here
            try:
                return real(package)
            except importlib.metadata.PackageNotFoundError:
                return "0.1.0"
        importlib.metadata.version = version
        sys.path[:0] = [str(pathlib.Path("src").resolve()), str(pathlib.Path(".").resolve())]
        try:
            found = getattr(importlib.import_module(module.strip()), function.strip(), None)
        except ModuleNotFoundError as error:
            raise AssertionError(f"the {name} entry is {scripts[name]!r}, but importing {module} failed: {error}") from None
        assert callable(found), f"the {name} entry is {scripts[name]!r}, but {module} has no function called {function}"
        return found

    def call(name, *args):
        """Run the command as the shell would: (exit code, everything printed)."""
        function, old, printed = command(name), sys.argv, io.StringIO()
        sys.argv = [name, *args]
        try:
            with contextlib.redirect_stdout(printed), contextlib.redirect_stderr(printed):
                result = function()
        except SystemExit as stop:
            result = stop.code
        finally:
            sys.argv = old
        if isinstance(result, str):
            printed.write(result)
            result = 1
        return int(result or 0), printed.getvalue()

    lines = [f"2026-10-31 12:{n:02}:05 ERROR db: timeout" for n in range(20, 30)]
    lines += [f"2026-10-31 13:{n:02}:05 ERROR db: timeout" for n in range(20, 27)]
    lines += ["2026-10-31 13:40:10 INFO web: started", "not a log line", "2026-10-31 13:41:00 ERROR auth: token expired"]
    pathlib.Path("app.log").write_text("\n".join(lines) + "\n", encoding="utf-8")

    status, text = call("logtool", "app.log")
    assert status == 0, f"logtool app.log should end with exit code 0, but it ended with {status} and printed {text[:300]!r}"
    assert "timeout" in text and re.search(r"(?<!\d)17(?!\d)", text), f"app.log has the error 'db: timeout' 17 times, so the report should show it with its count, but it printed {text[:400]!r}"


@case('A missing file', static=True)
def test_a_missing_file():
    import contextlib, importlib, importlib.metadata, io, pathlib, re, sys, tomllib

    parts = re.split(r"(?m)^#\s*-{2,}\s*([\w./-]+)\s*-{2,}\s*$", code)
    files = {name: text.lstrip("\n") for name, text in zip(parts[1::2], parts[2::2])}
    for name, text in files.items():
        pathlib.Path(name).parent.mkdir(parents=True, exist_ok=True)
        pathlib.Path(name).write_text(text, encoding="utf-8")

    def command(name):
        """The function that [project.scripts] gives for a command."""
        assert "pyproject.toml" in files, "Add a section for your pyproject.toml, starting with the line  # --- pyproject.toml ---"
        scripts = tomllib.loads(files["pyproject.toml"]).get("project", {}).get("scripts", {})
        assert name in scripts, f"[project.scripts] in pyproject.toml should have a command called {name}, but it has {sorted(scripts)}"
        module, _, function = scripts[name].partition(":")
        assert function, f"the {name} entry should look like package.module:function, but it is {scripts[name]!r}"
        real = importlib.metadata.version
        def version(package):  # your package isn't installed here
            try:
                return real(package)
            except importlib.metadata.PackageNotFoundError:
                return "0.1.0"
        importlib.metadata.version = version
        sys.path[:0] = [str(pathlib.Path("src").resolve()), str(pathlib.Path(".").resolve())]
        try:
            found = getattr(importlib.import_module(module.strip()), function.strip(), None)
        except ModuleNotFoundError as error:
            raise AssertionError(f"the {name} entry is {scripts[name]!r}, but importing {module} failed: {error}") from None
        assert callable(found), f"the {name} entry is {scripts[name]!r}, but {module} has no function called {function}"
        return found

    def call(name, *args):
        """Run the command as the shell would: (exit code, everything printed)."""
        function, old, printed = command(name), sys.argv, io.StringIO()
        sys.argv = [name, *args]
        try:
            with contextlib.redirect_stdout(printed), contextlib.redirect_stderr(printed):
                result = function()
        except SystemExit as stop:
            result = stop.code
        finally:
            sys.argv = old
        if isinstance(result, str):
            printed.write(result)
            result = 1
        return int(result or 0), printed.getvalue()

    try:
        status, text = call("logtool", "no-such-file.log")
    except OSError as error:
        raise AssertionError(f"logtool with a missing file crashed with {type(error).__name__}: show a clear message instead") from None
    assert status != 0, "logtool with a missing file should end with an exit code other than 0"
    assert text.strip(), "logtool with a missing file should say what is wrong"


@case('parser.py stands alone', static=True)
def test_parser_py_stands_alone():
    import contextlib, importlib, importlib.metadata, io, pathlib, re, sys, tomllib

    parts = re.split(r"(?m)^#\s*-{2,}\s*([\w./-]+)\s*-{2,}\s*$", code)
    files = {name: text.lstrip("\n") for name, text in zip(parts[1::2], parts[2::2])}
    for name, text in files.items():
        pathlib.Path(name).parent.mkdir(parents=True, exist_ok=True)
        pathlib.Path(name).write_text(text, encoding="utf-8")

    def command(name):
        """The function that [project.scripts] gives for a command."""
        assert "pyproject.toml" in files, "Add a section for your pyproject.toml, starting with the line  # --- pyproject.toml ---"
        scripts = tomllib.loads(files["pyproject.toml"]).get("project", {}).get("scripts", {})
        assert name in scripts, f"[project.scripts] in pyproject.toml should have a command called {name}, but it has {sorted(scripts)}"
        module, _, function = scripts[name].partition(":")
        assert function, f"the {name} entry should look like package.module:function, but it is {scripts[name]!r}"
        real = importlib.metadata.version
        def version(package):  # your package isn't installed here
            try:
                return real(package)
            except importlib.metadata.PackageNotFoundError:
                return "0.1.0"
        importlib.metadata.version = version
        sys.path[:0] = [str(pathlib.Path("src").resolve()), str(pathlib.Path(".").resolve())]
        try:
            found = getattr(importlib.import_module(module.strip()), function.strip(), None)
        except ModuleNotFoundError as error:
            raise AssertionError(f"the {name} entry is {scripts[name]!r}, but importing {module} failed: {error}") from None
        assert callable(found), f"the {name} entry is {scripts[name]!r}, but {module} has no function called {function}"
        return found

    def call(name, *args):
        """Run the command as the shell would: (exit code, everything printed)."""
        function, old, printed = command(name), sys.argv, io.StringIO()
        sys.argv = [name, *args]
        try:
            with contextlib.redirect_stdout(printed), contextlib.redirect_stderr(printed):
                result = function()
        except SystemExit as stop:
            result = stop.code
        finally:
            sys.argv = old
        if isinstance(result, str):
            printed.write(result)
            result = 1
        return int(result or 0), printed.getvalue()

    import ast
    parsers = [name for name in files if name.split("/")[-1] == "parser.py"]
    assert parsers, "Put the parsing and summarising in parser.py"
    for node in ast.walk(ast.parse(files[parsers[0]])):
        modules = [a.name for a in node.names] if isinstance(node, ast.Import) else [node.module] if isinstance(node, ast.ImportFrom) else []
        assert "argparse" not in modules, "parser.py imports argparse: keep the command line in cli.py"
        prints = isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "print"
        assert not prints, "parser.py calls print: return the values, and print them in cli.py"
