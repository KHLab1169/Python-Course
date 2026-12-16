# Coverage feedback

Parse coverage JSON and tell the model exactly which lines and branches are still missed.

Name the function `missing_report(report, module_file, source)`: report is the parsed JSON, module_file a name such as pricing.py, and source the text of that module. It returns the text for the model.

## Hints

- With --cov-branch, coverage's JSON report has missing_lines and missing_branches for each file. Find the entry whose path ends with your module's file name.
- Turn line numbers into something the model can act on: show the source line next to each number, and write branches as 'line 7 -> line 9' or '-> exit' when the target is negative.
- Wire it up: a make_toolbox function that runs the tests through the runner, keeps the last report, and serves get_coverage from it so the agent does not pay for a second test run.

## Explanation

A bare list of line numbers forces the model to count lines in a file it read several turns ago; showing the source next to each number makes the next test obvious. Branch data catches the cases line coverage misses, such as an if with no else whose false path never ran. Reusing the last report keeps one test run per coverage check. A common mistake is matching the report entry by exact path, which breaks because coverage records paths relative to the temporary copy.

## Checklist

- Parse coverage JSON and tell the model exactly which lines and branches are still missed
- Missed lines are shown with their source, not only as numbers
- Missed branches say which way was never taken
- pytest passes on a fresh clone
- The code is split into functions with clear names, and has no leftover debug prints
