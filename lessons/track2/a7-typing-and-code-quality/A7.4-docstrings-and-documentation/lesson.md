# Docstrings and documentation

Docstring styles, doctest and writing a README that works.

## Idea

Documentation has layers. **Names and type hints** document what something is; **docstrings** document how to use it; a **README** documents the project as a whole. A docstring is the string literal right after a `def`, `class` or module line. Its first line is a one-sentence summary in the imperative ("Return the mean of the values."), followed if needed by a blank line and details: parameters, return value, exceptions raised and an example.

Projects pick one **style** and stick to it. Google style uses headings like `Args:`, `Returns:` and `Raises:`; NumPy style uses underlined sections; reStructuredText uses `:param x:` fields. All are read by `help()`, editors and documentation generators like Sphinx or MkDocs.

Examples in docstrings can be **doctests**: written as `>>>` sessions, they are run by `python -m doctest file.py -v` or `pytest --doctest-modules`, so they stay correct. The **README** answers, in order: what the project is, why it is useful, how to install it, how to use it (with a real example and its output), and how to contribute or run the tests. Write it for someone who has never seen the code and has two minutes.

## How

- First line: imperative summary ending with a period; blank line; details.
- Google style: `Args:`, `Returns:`, `Raises:`, `Example:` sections.
- Document behaviour, not implementation; keep it next to the code it describes.
- Doctests: `>>> call` then expected output; run with `pytest --doctest-modules`.
- README: what, why, install, usage with real output, development, licence.
- `help(obj)` and `obj.__doc__` show docstrings.

## Common mistakes

**Docstrings that repeat the code** ("Loops over items and adds them"). Say what it does for the caller and what to watch for.

**Examples that are never run.** They rot. Make them doctests.

**A README without install steps or example output.** Readers leave before trying it.

## Key points

- First line: an imperative one-sentence summary.
- Pick one docstring style; document args, returns and raises.
- Doctests keep examples correct.
- READMEs answer what, why, install, usage and development in two minutes.
