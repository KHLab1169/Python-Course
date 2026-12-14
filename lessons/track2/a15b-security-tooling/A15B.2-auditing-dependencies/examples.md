# Examples for A15B.2

## Worked example: Auditing a requirements file

Three pinned packages, all a little out of date. pip-audit resolves the file (with Flask's own dependencies), checks every package, and lists each advisory with the versions that fix it; it exits with 1. In this run some advisories were listed twice, so count the unique ids: flask, requests and jinja2 each have two or three. Your output will differ, because new advisories are published all the time.

## Example 1: One line per package

`pip-audit -f json` gives each package's advisories with their aliases and fix versions. This script groups them, removes repeated ids, and works out the lowest version that fixes all of a package's advisories, which is the upgrade to make. It uses `packaging.version` (installed with pip-audit) because version strings don't sort as text: "3.1.10" comes after "3.1.9".
