# Dependency parser

Read pinned packages from requirements.txt and pyproject.toml.

Name the functions `parse_requirements(text)` and `parse_pyproject(text)`. Both return two lists: the pinned packages, as objects with name and version, and the names of the packages without an exact version. Names are in lower case, with a single hyphen for each run of hyphens, underscores and dots.

## Hints

- A requirements file has comments, blank lines, options such as -r or --hash, environment markers after a semicolon, and extras in square brackets. Strip all of those before matching.
- Match name==version with one regular expression and normalise the name the PEP 503 way. Anything that has a name but no exact pin goes into a separate unpinned list.
- For pyproject.toml use tomllib and read both project.dependencies and every list in project.optional-dependencies, then reuse the same spec parser.

## Explanation

Most real requirement files contain more than name==version lines, so the parser strips markers, extras, comments and options first. Normalising names prevents missing a vulnerability because the file says Jinja2 and the database says jinja2. Silently dropping unpinned packages is the common mistake; reporting them tells the user what could not be checked.

## Checklist

- Read pinned packages from requirements.txt and pyproject.toml
- Comments, options, extras and environment markers are handled, and names are normalised
- Entries without an exact version are listed as skipped, not dropped silently
- pytest passes on a fresh clone
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
