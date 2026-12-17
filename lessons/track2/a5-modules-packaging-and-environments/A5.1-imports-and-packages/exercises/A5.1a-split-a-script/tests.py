"""Hidden tests for exercise A5.1a, "Split a script".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('A package of three modules')
def test_a_package_of_three_modules():
    import pathlib, re
    parts = re.split(r"(?m)^#\s*-{2,}\s*([\w./-]+)\s*-{2,}\s*$", code)
    files = dict(zip(parts[1::2], parts[2::2]))
    inits = sorted((f for f in files if f.endswith("/__init__.py")), key=len)
    assert inits, "Start the package with a line like # --- textstats/__init__.py ---"
    folder = inits[0].removesuffix("/__init__.py")
    package = folder.rsplit("/", 1)[-1]
    files = {file.removeprefix(folder.removesuffix(package)): text for file, text in files.items()}
    modules = [f for f in files if f.startswith(package + "/") and f.endswith(".py") and not f.endswith("__init__.py")]
    import sys
    sys.path.insert(0, str(pathlib.Path(folder).parent.resolve()))

    assert len(modules) >= 3, f"The package {package} has the modules {modules}: split the script into three. Start each file with a line like # --- {package}/loader.py ---"


@case('Its public names')
def test_its_public_names():
    import pathlib, re
    parts = re.split(r"(?m)^#\s*-{2,}\s*([\w./-]+)\s*-{2,}\s*$", code)
    files = dict(zip(parts[1::2], parts[2::2]))
    inits = sorted((f for f in files if f.endswith("/__init__.py")), key=len)
    assert inits, "Start the package with a line like # --- textstats/__init__.py ---"
    folder = inits[0].removesuffix("/__init__.py")
    package = folder.rsplit("/", 1)[-1]
    files = {file.removeprefix(folder.removesuffix(package)): text for file, text in files.items()}
    modules = [f for f in files if f.startswith(package + "/") and f.endswith(".py") and not f.endswith("__init__.py")]
    import sys
    sys.path.insert(0, str(pathlib.Path(folder).parent.resolve()))

    import importlib
    module = importlib.import_module(package)
    names = getattr(module, "__all__", None)
    assert names, f"List the public names in __all__ in {package}/__init__.py"
    missing = [name for name in names if not hasattr(module, name)]
    assert not missing, f"__all__ has {missing[0]!r}, but {package} doesn't have that name: import it in __init__.py"


@case('Relative imports')
def test_relative_imports():
    import pathlib, re
    parts = re.split(r"(?m)^#\s*-{2,}\s*([\w./-]+)\s*-{2,}\s*$", code)
    files = dict(zip(parts[1::2], parts[2::2]))
    inits = sorted((f for f in files if f.endswith("/__init__.py")), key=len)
    assert inits, "Start the package with a line like # --- textstats/__init__.py ---"
    folder = inits[0].removesuffix("/__init__.py")
    package = folder.rsplit("/", 1)[-1]
    files = {file.removeprefix(folder.removesuffix(package)): text for file, text in files.items()}
    modules = [f for f in files if f.startswith(package + "/") and f.endswith(".py") and not f.endswith("__init__.py")]
    import sys
    sys.path.insert(0, str(pathlib.Path(folder).parent.resolve()))

    texts = [text for file, text in files.items() if file.startswith(package + "/") and file.endswith(".py")]
    assert any(re.search(r"(?m)^\s*from\s+\.", text) for text in texts), "Import siblings with a relative import, such as from .loader import read_words"
