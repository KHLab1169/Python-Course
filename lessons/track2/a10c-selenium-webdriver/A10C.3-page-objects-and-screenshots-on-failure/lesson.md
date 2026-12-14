# Page objects and screenshots on failure

Move locators and waits into a page object so tests read like requirements, make each action wait for its own result, and add a pytest hook that saves a screenshot and the page's HTML whenever a browser test fails.

## Idea

**Page objects matter more in Selenium.** In A10B a page object mostly held locators. With Selenium it also holds the **waits**: every action that changes the page should wait until its result has arrived before returning. Then tests can't forget to wait, and the wait for "the form was submitted" is written once. A page object method such as `sign(name, message)` fills the fields, clicks, and waits for the new page; `count()` and `entries()` read the current state. Keep assertions in the tests, so a failure points at the test that cares.

**Waiting for "the page changed".** After a form submit, the simplest reliable signal is that the old page is gone: keep a reference to the old `<html>` element and wait for `EC.staleness_of(old_html)`. That works whatever the new page shows, including an error.

**Screenshots on failure.** A failed browser test in CI is hard to understand from a traceback alone. pytest calls the hook `pytest_runtest_makereport` for each phase of a test (setup, call, teardown); a hook wrapper in `conftest.py` can store each phase's report on the test item. The `driver` fixture, after `yield`, checks whether the call failed and, if so, saves `driver.save_screenshot(...)` and `driver.page_source` into an `artifacts/` folder before quitting. CI then uploads that folder, as A10B.5 did with Playwright traces.

**Name the artifacts after the test.** `request.node.name` gives the test's name, including any parametrize id; replace characters that aren't safe in file names.

## How

- `class GuestbookPage: def __init__(self, driver, base_url)`; `open()` returns `self`.
- Actions wait for their result: `old = driver.find_element(By.TAG_NAME, "html")`, click, `WebDriverWait(driver, 5).until(EC.staleness_of(old))`.
- Queries return plain values: `count()`, `entries()`, `error()`.
- Hook: `@pytest.hookimpl(wrapper=True) def pytest_runtest_makereport(item, call): report = yield; setattr(item, "rep_" + report.when, report); return report`.
- In the driver fixture after `yield`: `if request.node.rep_call.failed:` save the screenshot and the HTML.
- `driver.save_screenshot(path)`; `Path(...).write_text(driver.page_source)`.

## Common mistakes

**Page objects without waits.** Every test then needs its own wait after each action, and one that forgets is flaky. Put the wait in the action.

**Assertions inside page objects.** A failure then points into the page object instead of at the test that cared. Return values; assert in the test.

**Screenshots taken after `quit()`.** The browser is gone by then. Save artifacts before quitting.

**Artifacts overwriting each other.** A fixed name like `failure.png` keeps only the last one. Name files after the test.

## Key points

- Page objects hold locators and the waits; tests hold the assertions.
- Wait for the old page to go stale after a submit.
- A `pytest_runtest_makereport` hook wrapper lets fixtures see whether the test failed.
- Save a screenshot and the HTML on failure, named after the test, before `quit()`.
