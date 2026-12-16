"""Hidden tests for exercise S1.1b, "Repository skeleton".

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

    command("intrusion-watch")


@case('intrusion-watch --help', static=True)
def test_intrusion_watch_help():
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

    status, text = call("intrusion-watch", "--help")
    assert status == 0, f"intrusion-watch --help should end with exit code 0, but it ended with {status}"
    assert "usage" in text.lower(), f"intrusion-watch --help should print how to use it, but it printed {text[:200]!r}"


@case('The src layout and a test', static=True)
def test_the_src_layout_and_a_test():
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

    assert any(name.startswith("src/intrusion_watch/") or "/src/intrusion_watch/" in name for name in files), f"the package should be in src/intrusion_watch, but your files are: {', '.join(files) or 'none'}"
    assert any(re.search(r"(?m)^\s*(?:async )?def test", text) for name, text in files.items() if name.split("/")[-1].startswith("test")), "add a test file, such as tests/test_smoke.py, with one test function"


@case('Both sample logs', static=True)
def test_both_sample_logs():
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

    logs = [text for name, text in files.items() if "sample_logs/" in name]
    assert logs, f"add the sample logs, such as sample_logs/auth.log; your files are: {', '.join(files)}"
    assert any("sshd" in text for text in logs), "none of your sample logs has lines from sshd"
    assert any(re.search(r'"(GET|POST|HEAD) \S+ HTTP/[\d.]+" \d{3}', text) for text in logs), 'none of your sample logs has nginx access lines, with a part like "GET /about HTTP/1.1" 200'
