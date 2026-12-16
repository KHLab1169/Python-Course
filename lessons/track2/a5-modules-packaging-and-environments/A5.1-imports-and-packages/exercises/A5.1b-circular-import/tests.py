"""Hidden tests for exercise A5.1b, "Circular import".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('The broken version fails', static=True)
def test_the_broken_version_fails():
    import contextlib, io, os, pathlib, re, runpy, sys

    parts = re.split(r"(?m)^#\s*-{2,}\s*([\w./-]+)\s*-{2,}\s*$", code)
    files = {name: text.lstrip("\n") for name, text in zip(parts[1::2], parts[2::2])}

    def run(folder):
        """Run folder/main.py from inside the folder: the error it raised, or None."""
        names = [name for name in files if name.startswith(folder + "/")]
        assert folder + "/main.py" in names, f"Add a section for {folder}/main.py, the file you run (there are sections for: {', '.join(files) or 'none'})"
        for name in names:
            pathlib.Path(name).parent.mkdir(parents=True, exist_ok=True)
            pathlib.Path(name).write_text(files[name], encoding="utf-8")
        own = {pathlib.Path(name).stem for name in names} | {pathlib.Path(name).parts[1] for name in names}
        hidden = {name: sys.modules.pop(name) for name in own if name in sys.modules}
        path = list(sys.path)
        sys.path.insert(0, os.path.abspath(folder))
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                runpy.run_path(folder + "/main.py", run_name="__main__")
        except (Exception, SystemExit) as error:
            return error
        finally:
            sys.path[:] = path
            for name in own:
                sys.modules.pop(name, None)
            sys.modules.update(hidden)

    error = run("broken")
    assert error is not None, "broken/main.py ran without an error, so there is no circular import in it"
    assert isinstance(error, (ImportError, AttributeError)), f"broken/main.py should fail because of the circular import, but it raised {type(error).__name__}: {error}"
    assert not isinstance(error, ModuleNotFoundError), f"broken/main.py can't find a file: {error}"


@case('The first fix runs', static=True)
def test_the_first_fix_runs():
    import contextlib, io, os, pathlib, re, runpy, sys

    parts = re.split(r"(?m)^#\s*-{2,}\s*([\w./-]+)\s*-{2,}\s*$", code)
    files = {name: text.lstrip("\n") for name, text in zip(parts[1::2], parts[2::2])}

    def run(folder):
        """Run folder/main.py from inside the folder: the error it raised, or None."""
        names = [name for name in files if name.startswith(folder + "/")]
        assert folder + "/main.py" in names, f"Add a section for {folder}/main.py, the file you run (there are sections for: {', '.join(files) or 'none'})"
        for name in names:
            pathlib.Path(name).parent.mkdir(parents=True, exist_ok=True)
            pathlib.Path(name).write_text(files[name], encoding="utf-8")
        own = {pathlib.Path(name).stem for name in names} | {pathlib.Path(name).parts[1] for name in names}
        hidden = {name: sys.modules.pop(name) for name in own if name in sys.modules}
        path = list(sys.path)
        sys.path.insert(0, os.path.abspath(folder))
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                runpy.run_path(folder + "/main.py", run_name="__main__")
        except (Exception, SystemExit) as error:
            return error
        finally:
            sys.path[:] = path
            for name in own:
                sys.modules.pop(name, None)
            sys.modules.update(hidden)

    error = run("fix1")
    assert error is None, f"fix1/main.py should run without errors, but it raised {type(error).__name__}: {error}"


@case('The second fix runs', static=True)
def test_the_second_fix_runs():
    import contextlib, io, os, pathlib, re, runpy, sys

    parts = re.split(r"(?m)^#\s*-{2,}\s*([\w./-]+)\s*-{2,}\s*$", code)
    files = {name: text.lstrip("\n") for name, text in zip(parts[1::2], parts[2::2])}

    def run(folder):
        """Run folder/main.py from inside the folder: the error it raised, or None."""
        names = [name for name in files if name.startswith(folder + "/")]
        assert folder + "/main.py" in names, f"Add a section for {folder}/main.py, the file you run (there are sections for: {', '.join(files) or 'none'})"
        for name in names:
            pathlib.Path(name).parent.mkdir(parents=True, exist_ok=True)
            pathlib.Path(name).write_text(files[name], encoding="utf-8")
        own = {pathlib.Path(name).stem for name in names} | {pathlib.Path(name).parts[1] for name in names}
        hidden = {name: sys.modules.pop(name) for name in own if name in sys.modules}
        path = list(sys.path)
        sys.path.insert(0, os.path.abspath(folder))
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                runpy.run_path(folder + "/main.py", run_name="__main__")
        except (Exception, SystemExit) as error:
            return error
        finally:
            sys.path[:] = path
            for name in own:
                sys.modules.pop(name, None)
            sys.modules.update(hidden)

    error = run("fix2")
    assert error is None, f"fix2/main.py should run without errors, but it raised {type(error).__name__}: {error}"


@case('Two different fixes', static=True)
def test_two_different_fixes():
    import contextlib, io, os, pathlib, re, runpy, sys

    parts = re.split(r"(?m)^#\s*-{2,}\s*([\w./-]+)\s*-{2,}\s*$", code)
    files = {name: text.lstrip("\n") for name, text in zip(parts[1::2], parts[2::2])}

    def run(folder):
        """Run folder/main.py from inside the folder: the error it raised, or None."""
        names = [name for name in files if name.startswith(folder + "/")]
        assert folder + "/main.py" in names, f"Add a section for {folder}/main.py, the file you run (there are sections for: {', '.join(files) or 'none'})"
        for name in names:
            pathlib.Path(name).parent.mkdir(parents=True, exist_ok=True)
            pathlib.Path(name).write_text(files[name], encoding="utf-8")
        own = {pathlib.Path(name).stem for name in names} | {pathlib.Path(name).parts[1] for name in names}
        hidden = {name: sys.modules.pop(name) for name in own if name in sys.modules}
        path = list(sys.path)
        sys.path.insert(0, os.path.abspath(folder))
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                runpy.run_path(folder + "/main.py", run_name="__main__")
        except (Exception, SystemExit) as error:
            return error
        finally:
            sys.path[:] = path
            for name in own:
                sys.modules.pop(name, None)
            sys.modules.update(hidden)

    def version(folder):
        return {name.split("/", 1)[1]: re.sub(r"#.*|\s", "", text) for name, text in files.items() if name.startswith(folder + "/")}
    for folder in ("broken", "fix1", "fix2"):
        assert len(version(folder)) >= 3, f"{folder} needs main.py and at least two modules, but it has {sorted(version(folder))}"
    assert version("fix1") != version("fix2"), "fix1 and fix2 are the same code: find a second way"
