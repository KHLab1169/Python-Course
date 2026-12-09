# Formatting with dictionaries

Using dictionary values in format strings with format_map and f-strings.

## Idea

Dictionaries and string formatting fit together naturally. A dictionary is a set of named values, and a template like `"{title} by {author}"` is a sentence with named gaps. **format_map** fills each named gap with the value stored under the same key, so the template and the data can live in different places.

This matters when the wording changes more often than the code. An email template, a report line or a message in several languages can be stored as text, while the program supplies one dictionary per customer, per row or per language. The same template then works for every record.

f-strings can read from a dictionary too: `f"{book['title']}"`. The quotes inside must differ from the quotes around the f-string (before Python 3.12). For a template stored in a variable or a file, f-strings cannot help, because they are filled in at the moment the line runs; that is exactly when `format_map` or `format(**d)` is the right tool.

## How

- `template.format_map(d)` replaces each `{key}` with `d[key]`. A missing key raises a KeyError.
- `template.format(**d)` does the same; `**` unpacks the dictionary into named arguments.
- Format specs still work: `"{price:.2f}".format_map(item)`.
- In an f-string, index the dictionary inside the brackets: `f"{d['name']}"`.
- Extra keys in the dictionary are ignored; only the gaps in the template are used.

## Common mistakes

**Same quotes inside and outside an f-string.** `f"{book["title"]}"` fails before Python 3.12. Use `f"{book['title']}"`.

**A template gap with no matching key.** It raises a KeyError. Check the spelling of keys and gaps, or give every record the same keys.

**Writing an f-string for a template you store.** `template = f"{name}"` is filled in immediately, when `name` may not exist. Store a plain string and call `format_map` later.

## Key points

- `format_map(d)` and `format(**d)` fill `{key}` gaps from a dictionary.
- Format specs work inside the gaps as usual.
- In f-strings, index the dictionary with the other kind of quotes.
- Keep templates as plain strings when the data arrives later.
