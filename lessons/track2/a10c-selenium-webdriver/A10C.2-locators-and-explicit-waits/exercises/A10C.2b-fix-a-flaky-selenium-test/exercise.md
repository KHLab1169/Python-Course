# Fix a flaky Selenium test

The test in Example 2 passes on your computer and fails now and then in CI. List what makes it fragile, then rewrite it so it checks the same thing with no sleep, no implicit wait and no layout-dependent locators. Add a second test proving the refusal path has no entry, and make that "no entry" check fast.

## Hints

- There are four problems: the implicit wait, absolute XPaths, a button found by tag alone, and a fixed sleep before a single read.
- After clicking, wait for the count to change, then read the list.
- To check that something is absent, use find_elements and compare with an empty list: with no implicit wait it returns at once.

## Explanation

The sleep raced the page load: on a slow CI machine one second wasn't enough, and the single read then saw the old page. Waiting for the count to change ties the test to the event it actually depends on. The absolute XPaths broke whenever the form's layout changed, and the implicit wait would have made the absence check sit for three seconds every run.

## Checklist

- The four problems are listed with their causes
- No time.sleep and no implicitly_wait in the rewrite
- Locators by name, data-testid, aria-label or visible text
- A second test checks the refusal leaves no entry, using find_elements, and runs fast
