# Commit message checker

Write check_commit(message) that returns a list of problem codes for a commit message, in this exact order: type, length, period, case, blank-line. Return [] when the message is fine.

Specification:
- The header is the first line. It must look like type(scope)!: summary, where the scope in brackets and the ! are optional, and there is exactly one space after the colon.
- An empty message (or only whitespace) returns ["empty"]. A header that does not have that shape returns ["format"]. In both cases, return straight away.
- type: the type is not one of feat, fix, docs, test, refactor, perf, build, ci, chore, style, revert.
- length: the header is longer than 72 characters.
- period: the summary ends with a full stop.
- case: the summary starts with a capital letter.
- blank-line: there is a body, but the second line is not blank.

Examples:
- check_commit("feat(api): add shift endpoint") returns []
- check_commit("fix: Correct rounding.") returns ["period", "case"]
- check_commit("wip") returns ["format"]

Edge cases: types are lower case (Fix: is a format problem); exactly 72 characters is fine; feat!: marks a breaking change and is allowed.

## Hints

- Split off the header with message.split("\n")[0], and handle the empty message first.
- One regular expression can check the whole header shape: ^([a-z]+)(\([a-z0-9-]+\))?(!)?: (\S.*)$ with named groups.
- Collect problems in a list in the documented order; return early only for empty and format.

## Explanation

Validating the header shape first means the later rules can trust the named groups. Each remaining rule appends its code in the documented order, so the result is predictable and easy to test. Typical slips: making the scope required, checking 72 with >= instead of >, and forgetting that a body needs a blank line after the header.
