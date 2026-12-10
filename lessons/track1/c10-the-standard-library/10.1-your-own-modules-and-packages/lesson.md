# Your own modules and packages

Making a module, where Python looks for modules, the if __name__ == '__main__' test, and grouping modules into a package.

## Idea

A **module** is simply a `.py` file whose functions, classes and variables other files can use. If you save helper functions in `temperature.py`, any program in the same folder can write `import temperature` and call `temperature.c_to_f(30)`. Splitting a growing program into modules keeps each file short and focused, and lets you reuse code across projects.

When Python runs `import temperature`, it searches a list of folders called `sys.path`: first the folder of the program being run, then the standard library, then installed packages. The first `temperature.py` it finds wins. It runs that file **once**, top to bottom, and stores the result; later imports in the same program reuse it.

Because importing runs the whole file, test code at the bottom of a module would run every time someone imports it. The fix is the `if __name__ == "__main__":` test. Each module has a `__name__`: it is `"__main__"` when the file is run directly, and the module's own name when imported. Code under that test runs only when you start the file itself. A **package** goes one step further: a folder of modules, with an `__init__.py` file, imported with dots like `import shapes.circle`.

## How

- Any `file.py` is a module; `import file` (no `.py`) makes its names available as `file.name`.
- Python searches `sys.path`: the script's folder first, then the standard library and installed packages.
- A module runs once per program; later imports reuse it.
- `if __name__ == "__main__":` guards code that should run only when the file is started directly.
- A package is a folder of modules with an `__init__.py`; import with `import pkg.module` or `from pkg import module`.
- Never name your file after a standard module (`random.py`, `math.py`): it hides the real one.

## Common mistakes

**Naming your file like a standard module.** A `random.py` in your folder makes `import random` load your file. Rename it.

**Writing `import temperature.py`.** Leave out the extension: `import temperature`.

**Test code without the main guard.** It runs on every import. Put it under `if __name__ == "__main__":`.

**Expecting edits to show up after re-importing.** A module loads once per program. Restart the program (or use `importlib.reload` while experimenting).

## Key points

- A module is a `.py` file; `import name` runs it once and gives access to its names.
- Python finds modules through `sys.path`, starting with the script's own folder.
- `if __name__ == "__main__":` separates "run me" code from "import me" code.
- A package is a folder of modules with an `__init__.py`.
