# CI and handover

Add pytest.ini, a GitHub Actions workflow that keeps traces of failures, and a README section explaining how to run the suite, how to read a failure and what the team does with a flaky test.

## Hints

- pythonpath = . tests in pytest.ini lets the tests import shiftboard and pages without packaging anything.
- Reuse the lesson 5 workflow. The only change for a project layout is that pytest finds the tests through testpaths.
- The flaky-test policy should say what people do, in order: report it with the trace, skip it with a reason if it blocks others, fix it within a set time.

## Explanation

A suite only helps a team if anyone can run it and read its failures, so the README covers both. The flaky-test rule is the part teams most often skip: rerunning until green hides real race conditions, and a skip with an issue number keeps the problem visible. This is the same handover you would give developers when joining a team as its QA automation engineer.

## Checklist

- Add pytest.ini, a GitHub Actions workflow that keeps traces of failures, and a README section explaining how to run the suite, how to read a failure and what the team does with a flaky test
- You could explain each point out loud to someone else
