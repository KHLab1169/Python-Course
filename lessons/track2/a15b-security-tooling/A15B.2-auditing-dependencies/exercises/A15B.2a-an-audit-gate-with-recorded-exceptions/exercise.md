# An audit gate with recorded exceptions

Write audit_gate.py for CI. It reads a pip-audit JSON report (audit.json) and a list of recorded exceptions (ignores.json: each has an "id", a "reason" and an "expires" date like "2027-03-31"), and exits with 1 if anything needs attention, printing one line per problem. Problems are: an advisory that isn't covered by an exception (an exception covers it if its id is the advisory's id or one of its aliases); an exception whose date has passed; an exception with an empty reason; and an exception that matches no advisory in the report (it's out of date and should be removed). With no problems it prints "audit gate: ok" and exits with 0.

Put the logic in a function problems(report, ignores, today) that returns the list of lines, so the tests can pass in a fixed report, fixed exceptions and a fixed date, with no network. Write test_audit_gate.py for each rule.

## Hints

- Build a set of every id and alias per advisory; an exception matches if its id is in that set.
- date.fromisoformat("2027-03-31") turns the text into a date you can compare with today.
- Report each problem once, even if pip-audit lists an advisory twice.
- main() can call problems(..., date.today()) and sys.exit(1 if lines else 0).

## Explanation

The gate turns "we know about that one" from a memory into a file with a reason and a deadline. Matching aliases matters because the same problem can be reported as PYSEC, GHSA or CVE, depending on the database. Failing on an exception that matches nothing keeps the file honest: once a fix is installed, its exception must go, or it would silently cover a future problem with the same id.

## Checklist

- problems(report, ignores, today) checks the four rules; main() prints and sets the exit code
- Exceptions match an advisory's id or any alias
- Expired, unexplained and unused exceptions are problems
- test_audit_gate.py tests each rule with a fixed date and no network
