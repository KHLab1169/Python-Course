# Examples for A14.5

## Worked example: doctest: examples in the docstring that are also tests

The docstring follows the Google style (Args, Returns), which Sphinx's napoleon extension and MkDocs' mkdocstrings turn into reference pages, and its examples are run by doctest, so the documentation cannot drift from the code. In a project, pytest --doctest-modules runs them with the rest of your tests.

## Example 1: Reading docstrings like a documentation tool

`inspect` is what Sphinx, mkdocstrings and `help()` use: the summary line becomes the one-line description in tables of contents, and the signature and Args section become the parameter list. A checker can compare the two and flag parameters nobody documented, which is the exercise in this lesson.

## Example 2: A noxfile that runs what CI runs

`nox` alone runs every session; `nox -s lint` runs one. Each session gets a fresh virtual environment, so missing dependencies in pyproject.toml show up here instead of on a colleague's machine. A tox.ini with the same environments does the same job with configuration instead of code.
