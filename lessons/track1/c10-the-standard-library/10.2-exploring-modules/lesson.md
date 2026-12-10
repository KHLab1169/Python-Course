# Exploring modules

dir, help, __doc__, __all__ and __file__ to discover what a module offers, and reading its documentation and source.

## Idea

Nobody memorises a whole module. Python lets you ask a module what it contains while you work. `dir(module)` lists every name inside it; `help(module.name)` prints the documentation for one of them; the `__doc__` attribute holds the docstring as text. A minute at the `>>>` prompt with these tools often answers a question faster than a web search.

Modules also describe themselves. `__name__` is the module's name, and `__file__` is where its source file lives on disk (built-in modules written in C have none). Opening that file is a great way to learn how experienced programmers write Python: much of the standard library is plain, readable code.

`__all__` is a list a module can define to say which names are its public interface. It controls what `from module import *` brings in. Names starting with an underscore are left out of a star import anyway, but `__all__` makes the public list explicit. It does not stop anyone from importing other names directly; it is documentation that Python also uses.

## How

- `dir(module)` lists names; filter it with a comprehension, for example names that do not start with `_`.
- `help(thing)` shows the documentation; press `q` to leave the pager in a terminal.
- `thing.__doc__` is the docstring as a string.
- `module.__file__` gives the path to the source file, if there is one.
- `__all__ = ["a", "b"]` in a module lists what `from module import *` imports.
- The official documentation at docs.python.org/3/library lists every standard module.

## Common mistakes

**Using `from module import *` in programs.** It dumps unknown names into your file and hides where they came from. Import what you need by name.

**Expecting `__all__` to make names private.** It only affects star imports.

**Giving up before checking `help()`.** Most questions about parameters and return values are answered by the docstring.

## Key points

- `dir`, `help` and `__doc__` let you explore any module from the prompt.
- `__file__` shows where a module's source lives, and reading it is a good way to learn.
- `__all__` lists a module's public names for star imports.
- Prefer explicit imports over `import *`.
