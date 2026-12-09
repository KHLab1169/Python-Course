# Modern Python: what 3.12, 3.13 and 3.14 added

Template strings (t-strings) for safe HTML and SQL, deferred annotations, except without brackets, copy.replace, itertools.batched, the type statement, TypeIs and @deprecated, and the free-threaded build. The course editor runs Python 3.14.

## Idea

Python releases a new version every October, and most changes are small conveniences you pick up as you go. A few change how code is written, and interviewers and code reviewers notice when you use them well. The course editor runs **Python 3.14**, so everything here works in the page.

**Python 3.12** cleaned up generics and typing syntax: `type Pair[T] = tuple[T, T]` declares a type alias, and `def first[T](items: list[T]) -> T:` declares a generic function without `TypeVar`. f-strings got a proper grammar (quotes and backslashes inside the braces now work), `itertools.batched(data, 3)` splits an iterable into tuples of three, and `@typing.override` marks a method that must override a parent's. **Python 3.13** brought a new interactive shell with colours and multi-line editing, even friendlier error messages, `copy.replace(obj, field=value)` for changing a field of a frozen dataclass or named tuple, `@warnings.deprecated` to warn callers at run time and in type checkers, `typing.TypeIs` for precise type narrowing, and an experimental **free-threaded build** without the GIL.

**Python 3.14** adds **template strings** (PEP 750): `t"Hello {name}"` looks like an f-string but evaluates to a `Template` object that keeps the literal text and the values separate, so a function can escape HTML, parameterise SQL or structure log messages safely. **Annotations are evaluated lazily** (PEP 649 and 749): a type hint can name a class defined later in the file without quotes, and the new `annotationlib` module reads them as values or as strings. `except ValueError, TypeError:` no longer needs brackets (PEP 758), `uuid.uuid7()` makes time-ordered IDs that sort well in databases, `pathlib.Path` gained `copy()` and `move()`, `compression.zstd` adds Zstandard compression, and the free-threaded build is now officially supported.

## How

- New code: `type` aliases and `def f[T](...)` generics (3.12+); `TypeVar` only when you must support older versions.
- Use `itertools.batched` for chunks, `copy.replace` for modified copies of frozen dataclasses.
- Use t-strings wherever a value is inserted into another language: HTML, SQL, shell commands, log messages.
- Forward references in annotations need no quotes in 3.14; use `annotationlib.get_annotations` to read them.
- Check `sys.version_info` or `requires-python` before using new syntax in a library others install.

## Common mistakes

**Building HTML or SQL with f-strings.** The value is glued into the text and injection becomes possible; use t-strings, a template engine or query parameters.

**Using new syntax in a library that supports older Pythons.** Users on 3.12 get a SyntaxError on import; respect `requires-python`.

**Assuming free-threading speeds up everything.** It needs a special build, and extensions must support it; processes remain the safe default for CPU-bound work.

**`except ValueError, TypeError as e:`.** With `as`, brackets are still required: `except (ValueError, TypeError) as e:`.

## Key points

- 3.12: `type` aliases, `def f[T]` generics, `itertools.batched`, `@override`.
- 3.13: new REPL, `copy.replace`, `@deprecated`, `TypeIs`, experimental free-threading.
- 3.14: t-strings, lazy annotations and annotationlib, `except A, B:`, `uuid7`, `Path.copy`.
- t-strings keep text and values apart so values can be escaped or parameterised.
