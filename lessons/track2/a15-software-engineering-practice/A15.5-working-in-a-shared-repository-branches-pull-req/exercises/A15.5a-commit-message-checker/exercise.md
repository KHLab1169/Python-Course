# Commit message checker

Teams often enforce the Conventional Commits format in CI. Write check_commit(message), which returns a list of problems (an empty list for a good message). The first line is the subject.

Rules, reported in this order:
1. The subject matches type(scope): summary. The scope in brackets is optional and uses lower-case letters, digits and hyphens; a ! may follow for a breaking change; then a colon, one space and a non-empty summary. If not: "subject must look like 'type(scope): summary'". If it matches but the type is not in TYPES: "unknown type 'update'".
2. More than 72 characters: "subject is 75 characters; keep it to 72".
3. The subject ends with a full stop: "subject must not end with a full stop".
4. The summary starts with a capital letter (only checked when rule 1 matched): "summary starts with a lower-case letter".
5. A second line that is not blank: "leave the second line blank".
6. A ! without a body line starting with "BREAKING CHANGE: ": "a breaking change (!) needs a 'BREAKING CHANGE: ' line in the body".

Example: check_commit("fix: stop tips being split twice") is []; check_commit("feature: Add it.") reports the unknown type, the full stop and the capital letter.

## Hints

- Split the message into lines; the subject is lines[0]. One regular expression can capture type, optional (scope), optional ! and the summary.
- Check the rules in the listed order and append to a list; some rules only apply when the subject matched.
- For the breaking-change rule, look at the lines after the blank second line for one that starts with "BREAKING CHANGE: ".

## Explanation

A consistent subject line makes history searchable and lets tools build changelogs and choose version numbers: fix means a patch release, feat a minor one, and ! or BREAKING CHANGE a major one. Returning every problem in a fixed order makes the checker predictable in CI output. Real projects use commitlint or a pre-commit hook for this; writing one shows you exactly what those tools check.
