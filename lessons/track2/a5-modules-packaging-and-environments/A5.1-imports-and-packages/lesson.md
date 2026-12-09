# Imports and packages

How imports resolve, __init__.py, relative imports, __main__ and circular imports.

## Idea

`import shapes` does three things. It **finds** the module by searching the folders in `sys.path` in order (the script's own folder first, then the standard library, then installed packages). It **runs** the module's code once, top to bottom, creating a module object. And it **caches** that object in `sys.modules`, so every later import anywhere in the program gets the same object without running the code again. That caching is why module-level code runs only once, and why a module is a natural place for shared state like configuration.

A **package** is a folder of modules, usually with an `__init__.py` that runs when the package is imported and can choose what to expose. Inside a package, **relative imports** (`from .circle import area`, `from ..util import clamp`) refer to sibling modules without repeating the package name. Each module's `__name__` is its import name, except for the file you run directly, whose `__name__` is `"__main__"`; hence the `if __name__ == "__main__":` guard for code that should only run as a script. `python -m package.module` runs a module inside a package with its imports working correctly.

**Circular imports** (a imports b, b imports a) fail because one module is used before it has finished running. The fix is a better structure: move the shared code into a third module, or import inside the function that needs it.

## How

- Search order: `sys.path` (script folder, standard library, site-packages).
- `sys.modules` caches modules; a module's top-level code runs once.
- `__init__.py` runs on package import; re-export names there for a tidy public API.
- Relative imports inside packages: `from . import x`, `from .x import y`, `from ..pkg import z`.
- Guard script code with `if __name__ == "__main__":`; run package modules with `python -m pkg.mod`.
- Break cycles by moving shared code into a new module.

## Common mistakes

**Naming your file like a standard module** (`random.py`, `json.py`). Your file is found first and shadows the real one.

**Expecting a re-import to pick up edits.** Modules are cached; restart the program (or use `importlib.reload` in the REPL).

**Running a package module as a file** (`python pkg/mod.py`). Relative imports fail. Use `python -m pkg.mod`.

## Key points

- Import finds via `sys.path`, runs once, caches in `sys.modules`.
- Packages are folders with `__init__.py`; relative imports link siblings.
- `__name__ == "__main__"` only for the file being run; use `python -m` for package modules.
- Fix circular imports by restructuring.
