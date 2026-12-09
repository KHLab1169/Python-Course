# Audit dependencies

Read the project's dependencies and check them against the OSV vulnerability database.

## Idea

Your code is only part of your application: most of what runs is **dependencies**, and they have vulnerabilities too. The second half of the auditor reads the project's dependencies and checks them against **OSV** (osv.dev), Google's open vulnerability database, which aggregates advisories for PyPI and other ecosystems and offers a free JSON API.

Reading dependencies has a subtlety: what you declared is not what you run. `pyproject.toml` lists **ranges** (`requests>=2.28`), which say nothing about the exact version installed. A lock file (`uv.lock`, `poetry.lock`) or `pip freeze` output lists **pinned** versions, and only those can be checked precisely; transitive dependencies (the dependencies of your dependencies) appear only there. Normalise package names as PyPI does (lower case, runs of `-`, `_` and `.` become `-`), so `Jinja2`, `jinja2` and `python_dateutil`/`python-dateutil` match.

The OSV API takes a package name, ecosystem and version and returns matching vulnerabilities with IDs (GHSA-..., PYSEC-..., CVE aliases), a summary, severity and the versions that fix them. `/v1/querybatch` checks many packages in one request. Report each finding with the fixed version, so the action is obvious: "upgrade jinja2 to 3.1.4". Cache responses and handle network failures, because CI should not break when the API is briefly unreachable.

## How

- Read pins from a lock file or `pip freeze`; ranges from `pyproject.toml` only for information.
- Normalise names: `re.sub(r"[-_.]+", "-", name).lower()`.
- POST to `https://api.osv.dev/v1/query` with `{"package": {"name": n, "ecosystem": "PyPI"}, "version": v}`; or `/v1/querybatch`.
- Extract ID, aliases, summary and fixed versions from `affected[].ranges[].events`.
- Report "upgrade X to Y"; cache results; treat API errors as warnings, not crashes.

## Common mistakes

**Checking declared ranges instead of installed versions.** Ranges cannot be matched to advisories. Use the lock file.

**Ignoring transitive dependencies.** Most vulnerable packages are not ones you chose directly.

**Breaking CI whenever the vulnerability API hiccups.** Warn and retry; cache results.

## Key points

- Check pinned versions from a lock file, including transitive dependencies.
- Normalise package names as PyPI does.
- Query OSV (single or batch) and report the fixed version.
- Cache responses and degrade gracefully on network errors.
