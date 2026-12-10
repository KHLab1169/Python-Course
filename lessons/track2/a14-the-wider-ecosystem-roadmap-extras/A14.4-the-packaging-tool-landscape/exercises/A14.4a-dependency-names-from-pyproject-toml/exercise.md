# Dependency names from pyproject.toml

Write normalize(name) and dependency_names(toml_text, extras=False).

normalize(name) follows PEP 503: lower case, and every run of -, _ and . becomes a single -. normalize("Django.REST-framework") is "django-rest-framework".

dependency_names(toml_text, extras=False):
- Parse the text with tomllib.loads.
- Read the list [project].dependencies; with extras=True also every list in [project.optional-dependencies].
- Each entry is a requirement string such as "Requests[socks]>=2.31", "typing_extensions; python_version < '3.11'" or "mypkg @ git+https://...". Keep only the name at the start (letters, digits, ., _ and -), drop extras, versions, markers and URLs, and normalise it.
- Return the names sorted, each once.
- A file without a [project] table or without dependencies gives []. Invalid TOML raises ValueError (tomllib.TOMLDecodeError already is one).

Example: dependencies ["Requests[socks]>=2.31", "requests>=2.0", "typing_extensions"] give ["requests", "typing-extensions"].

## Hints

- normalize is one re.sub: replace the pattern [-_.]+ with "-", then lower-case the result.
- tomllib.loads(text) gives nested dictionaries; use .get("project", {}) and .get("dependencies", []) so missing tables are fine.
- A regular expression anchored at the start, ^\s*([A-Za-z0-9][A-Za-z0-9._-]*), picks the name out of every requirement form; collect into a set, then return sorted(names).

## Explanation

Requirement strings (PEP 508) can carry extras, version specifiers, environment markers and direct URLs, but the name always comes first, so matching the name at the start is more robust than splitting on every possible operator. Normalising names matters because PyPI treats Django_Rest.Framework and django-rest-framework as the same project; tools such as pip, uv and pip-audit compare normalised names. This is the first step of a dependency audit: compare the names with an allow-list, a lock file or a vulnerability database.
