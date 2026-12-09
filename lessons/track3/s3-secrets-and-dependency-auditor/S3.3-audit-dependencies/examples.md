# Examples for S3.3

## Worked example: Read dependencies with tomllib and normalise names

Vulnerability databases key packages by their normalised name, so Jinja2 and jinja2 must be treated as the same package. Only exact pins (==) can be checked precisely; ranges are reported separately.

## Example 1: Reading pins and normalising names

After normalisation, `Requests`/`requests` and `python_dateutil`/`python-dateutil` match. The declared ranges say what is allowed, but only the pinned versions can be checked against advisories, and three of the six installed packages are transitive: they appear nowhere in `pyproject.toml`.

## Example 2: Querying an OSV-style API, with a cache and a fallback

A local server returns OSV-shaped responses so the example runs offline; the real tool posts the same JSON to `api.osv.dev`. Each finding names the advisory, its CVE alias and, most usefully, the version to upgrade to. When the API is unreachable, the result is a warning rather than a crash, and successful answers are cached.
