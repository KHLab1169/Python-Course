# Building and sharing

Building wheels, uploading to TestPyPI, and making a standalone program with PyInstaller.

## Idea

Once a project is packaged, you can **build** it into files that others install. `python -m build` (after `pip install build`) produces two files in a `dist/` folder: a **source distribution** (`.tar.gz`, the source code plus metadata) and a **wheel** (`.whl`, a ready-to-install archive). Wheels install quickly because nothing needs to be built on the user's machine.

To share a package publicly, upload it to **PyPI**, the Python Package Index, with `twine upload dist/*`. Practise first on **TestPyPI**, a separate sandbox, so mistakes do not end up on the real index; package names and versions there are first come, first served, and an uploaded version can never be replaced. Bump the version number in `pyproject.toml` for every release.

Not everyone has Python installed. **PyInstaller** bundles your script, the modules it uses and a Python interpreter into a single folder or executable that runs on its own (`pyinstaller --onefile app.py`). Build on each operating system you want to support: a Windows executable must be built on Windows.

## How

- `pip install build`, then `python -m build` → `dist/name-version.tar.gz` and `dist/name-version-py3-none-any.whl`.
- Test the wheel in a fresh virtual environment: `pip install dist/name-version-py3-none-any.whl`.
- `pip install twine`; `twine upload --repository testpypi dist/*` for practice, then `twine upload dist/*`.
- Each upload needs a new version number (for example 0.1.0 → 0.1.1).
- `pip install pyinstaller`; `pyinstaller --onefile app.py` creates `dist/app` (or `app.exe`).
- Build standalone executables on each target system.

## Common mistakes

**Uploading to the real PyPI first.** Versions cannot be replaced. Practise on TestPyPI.

**Reusing a version number.** PyPI rejects it. Bump the version for every release.

**Not testing the built wheel in a clean environment.** Files missing from the package only show up there.

**Expecting one PyInstaller build to run everywhere.** Build on each operating system.

## Key points

- `python -m build` creates a source distribution and a wheel in `dist/`.
- A wheel is a ZIP with the package and metadata; its name encodes version and compatibility.
- Upload with twine, to TestPyPI first; every release needs a new version.
- PyInstaller bundles a program with Python for people who do not have it installed.
