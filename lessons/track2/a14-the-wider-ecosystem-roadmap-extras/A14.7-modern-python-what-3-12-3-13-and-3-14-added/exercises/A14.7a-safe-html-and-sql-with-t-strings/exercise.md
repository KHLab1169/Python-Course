# Safe HTML and SQL with t-strings

Python 3.14 adds template strings: t"Hi {name}" looks like an f-string, but instead of a str it gives a string.templatelib.Template that keeps the text and the values apart. Iterating a Template yields its parts in order: str for the text and Interpolation objects (with value, conversion and format_spec) for each {...}. Write two functions.

html(template):
- Keep the text parts as they are.
- For each interpolation, apply its conversion (!r, !s or !a) and format spec the way an f-string would, then escape the result with html.escape(..., quote=True).
- If an interpolation's value is itself a Template, render it with html() instead of escaping it, so fragments can be nested.
- A plain str raises TypeError: an f-string has already mixed markup and values together.

sql(template) returns (query, params):
- Text parts go into the query; each value becomes a ? placeholder and is added to params, in order.
- A nested Template adds its own text to the query and its values to params.
- A plain str raises TypeError.

Examples: html(t"<p>{name}</p>") with name = "<b>" gives "<p>&lt;b&gt;</p>"; sql(t"SELECT * FROM staff WHERE name = {name}") gives ("SELECT * FROM staff WHERE name = ?", [name]).

Edge cases: {price:,.2f} formats before escaping; html(t"") is ""; the query from sql() runs safely with sqlite3 even when a value contains quotes.

## Hints

- Check isinstance(template, Template) first and raise TypeError otherwise; then loop with for part in template.
- A part is either a str (keep it) or an Interpolation: look at part.value, part.conversion ("r", "s", "a" or None) and part.format_spec, and finish with format(value, part.format_spec).
- For a nested Template call the same function recursively; in sql(), extend the outer params with the inner ones.

## Explanation

A t-string gives the function receiving it both halves of the string: the trusted text written by the programmer and the untrusted values. Escaping only the values (html) or replacing them with placeholders (sql) is exactly what template engines and database drivers do, now with a language feature behind it, which is why PEP 750 calls out HTML, SQL, logging and shell commands as the main uses. Refusing plain str matters: once an f-string has run, the boundary is gone and no function can recover it.
