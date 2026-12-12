# Screenshots on failure

Add the failure hook to your guestbook project's conftest.py: when a test's call phase fails, save a screenshot and the page's HTML into artifacts/, named after the test (including any parametrize id), before the browser quits. Also save the browser's console log on failure if you use Chrome. Prove it works with a deliberately failing test, then mark that test xfail(strict=True) so the suite stays green and the artifacts are still written.

## Hints

- The hook wrapper stores each phase's report on the item; the driver fixture takes request and reads request.node.rep_call after yield.
- An xfail test's call report has failed set to False (it's reported as skipped, with wasxfail set), so check report.failed or hasattr(report, "wasxfail").
- Chrome's console log: options.set_capability("goog:loggingPrefs", {"browser": "ALL"}), then driver.get_log("browser").

## Explanation

The hook gives fixtures something pytest doesn't by default: the test's outcome. Saving the screenshot, HTML and console log at the moment of failure means a CI failure can be understood from the artifacts alone, without rerunning anything. Checking wasxfail as well keeps the evidence for expected failures, which is useful while a known bug is still open.

## Checklist

- The hook wrapper stores each phase's report on the test item
- On failure: a screenshot, the HTML and the console log in artifacts/, named after the test, saved before quit()
- Names are safe for file systems, including parametrize ids
- A deliberately failing test, marked xfail(strict=True), still writes its artifacts: check the folder after the run
