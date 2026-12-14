# Auditing dependencies

Find known vulnerabilities in the packages your project installs with pip-audit, read an advisory to decide what to do, pin and lock versions so audits mean something, and record the rare exception with a reason and an expiry date.

## Idea

Most of the code your app runs isn't yours: a Flask app with a handful of dependencies installs a dozen packages, each written by other people. When a security problem is found in one of them, it gets an **advisory** in a public database, with an id (`PYSEC-...` in the Python Packaging Advisory Database, `GHSA-...` on GitHub, and usually a `CVE-...` number too, all aliases of the same problem), the affected versions, and the versions that fix it.

**pip-audit** checks your packages against those databases. `pip-audit -r requirements.txt` resolves the file, including the packages your packages need (the **transitive** dependencies), and lists each known vulnerability with its id and fix versions; `pip-audit` with no arguments checks the current environment. It exits with 1 when it finds anything, so CI can fail on it. It needs the internet, because the databases change every day: code that passed yesterday can fail today without a single change, which is why audits also run on a schedule.

**Pin, then audit.** An audit of `flask>=3` says little, because what gets installed depends on the day. Pin exact versions (`flask==3.1.3`) or, better, use a **lock file** that pins every package including transitive ones (`uv lock`, or `pip-compile --generate-hashes` from pip-tools). With hashes, `pip install --require-hashes -r requirements.txt` also refuses a package whose contents changed, which protects against a tampered upload. A tool like Dependabot (this course's own repositories use it) then opens a pull request whenever a pinned version has a fix.

**Read before you upgrade, and upgrade anyway.** Each advisory says what's affected: Flask's `SECRET_KEY_FALLBACKS` bug only matters if you use key rotation. Reading it tells you how urgent the fix is, not whether to apply it. Usually the fix is a patch release with no other changes, so upgrading is cheaper than arguing.

**Exceptions are written down.** Sometimes no fix exists yet, or the fix needs a large upgrade. `pip-audit --ignore-vuln PYSEC-...` skips one advisory, but an ignore without a record becomes permanent. Keep each one in the repository with the reason and an expiry date, and make CI fail when the date passes, so someone looks again.

## How

- `pip install pip-audit`; `pip-audit -r requirements.txt`, or `pip-audit` for the current environment.
- `-f json` for a machine-readable report; `--fix` upgrades what it can in the current environment.
- `--ignore-vuln ID` for a recorded exception; keep the reason and expiry date next to it.
- Pin and lock: `uv lock`, or `pip-compile --generate-hashes requirements.in`; install with `--require-hashes`.
- Run the audit in CI on every change and on a weekly schedule.
- Upgrade to the fix version, run the tests, commit the new lock file.

## Common mistakes

**Auditing unpinned requirements.** The result describes whatever was newest that day, not what's in production.

**Only auditing direct dependencies.** Most vulnerable code is a dependency's dependency. Audit the resolved set or the lock file.

**Ignoring without an expiry.** The exception outlives the reason for it. Every ignore gets a reason and a date.

**Only auditing when the code changes.** New advisories appear for old versions every week. Schedule the audit.

## Key points

- Advisories have ids, affected versions and fix versions; PYSEC, GHSA and CVE ids can name the same problem.
- pip-audit checks resolved requirements or an environment and fails when it finds something.
- Pin and lock, with hashes, so the audit describes what really runs.
- Upgrade to the fix; record any exception with a reason and an expiry date; audit on a schedule.
