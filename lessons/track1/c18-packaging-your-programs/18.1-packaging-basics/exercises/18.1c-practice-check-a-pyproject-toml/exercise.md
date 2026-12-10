# Practice: Check a pyproject.toml

Before building a package, a quick check of pyproject.toml catches the mistakes that make a build fail or an install misbehave. Python reads TOML with the standard library module tomllib.

Specification: check_project(text) takes the text of a pyproject.toml and returns a dict {"name": ..., "version": ..., "scripts": {command: target}} if it is valid. Otherwise it raises ValueError with a message listing every problem found, joined with "; ".
Problems to look for:
- the text is not valid TOML ("not valid TOML", and stop there);
- no [project] table ("no [project] table", and stop there);
- project.name missing, or containing characters other than letters, digits, ".", "-" and "_" ("bad name");
- project.version missing ("no version");
- a script target without exactly one ":" between a module and a function ("bad script NAME").
A missing [project.scripts] table means no scripts.

Example: for a file with name = "tea-timer", version = "1.4.0" and tea = "tea_timer.cli:main" under [project.scripts], check_project returns {"name": "tea-timer", "version": "1.4.0", "scripts": {"tea": "tea_timer.cli:main"}}.

## Hints

- tomllib.loads(text) parses the text into dicts and lists; catch tomllib.TOMLDecodeError around it.
- Collect problems in a list instead of raising at the first one, then raise ValueError('; '.join(problems)) at the end if there are any.
- target.partition(":") gives (module, ":", function); check that both sides are non-empty and that the function part has no further ":".

## Explanation

Reporting every problem at once saves round trips: fixing one error only to meet the next is the frustrating experience this check avoids, and real validators such as validate-pyproject work the same way. The script check matches what pip does when it creates the tea command: it imports tea_timer.cli and calls main, so a dot where the colon should be gives an installed command that crashes on first use.
