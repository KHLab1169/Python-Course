# Locators and explicit waits

Find elements with the By strategies (ID, NAME, CSS selectors and XPath), choose locators that survive a redesign, wait for exactly the condition you need with WebDriverWait and expected conditions, and recognise the two classic Selenium failures: NoSuchElementException and StaleElementReferenceException.

## Idea

**Locators.** `driver.find_element(By.X, value)` returns the first match and raises `NoSuchElementException` when there is none; `find_elements` returns a list, empty when nothing matches. The strategies are `By.ID`, `By.NAME`, `By.CSS_SELECTOR`, `By.XPATH`, `By.LINK_TEXT`, `By.TAG_NAME` and `By.CLASS_NAME`. Prefer what the page promises to keep: an `id`, a form field's `name`, a `data-testid`. CSS paths such as `form > div:nth-child(2) input` and absolute XPaths such as `/html/body/form/label[1]/input` break with any layout change. Selenium has no "find by label" or "find by role" like Playwright; XPath can do it when you need to: `//label[contains(., 'Name')]//input`, `//button[normalize-space()='Sign']`.

**Selenium doesn't wait for you.** `driver.get()` waits for the page's load event, and that is all. After a click that submits a form, or when JavaScript adds content later, the next `find_element` runs immediately, perhaps against the old page. Playwright's `expect` retries automatically; in Selenium **you** say what to wait for.

**Explicit waits.** `WebDriverWait(driver, 5).until(condition)` checks the condition again and again (every half second by default) until it's true or the time runs out, then raises `TimeoutException`. `selenium.webdriver.support.expected_conditions` (imported as `EC`) has the common ones: `visibility_of_element_located`, `element_to_be_clickable`, `text_to_be_present_in_element`, `title_is`, `staleness_of`. Any function that takes the driver and returns something truthy works too: `until(lambda d: len(d.find_elements(By.CSS_SELECTOR, "li")) == 2)`.

**Don't sleep, and don't mix waits.** `time.sleep(2)` is too long on a fast machine and too short on a slow one. An **implicit wait** (`driver.implicitly_wait(5)`) makes every `find_element` retry, which sounds handy but makes "this element should **not** exist" checks take the full timeout, and mixing it with explicit waits gives unpredictable timings. Use explicit waits only.

**Stale elements.** A found element is a reference to one node in one version of the page. After the page reloads or the node is redrawn, using it raises `StaleElementReferenceException`. Find elements again after anything that changes the page, or wait for the old one to go stale (`EC.staleness_of(old)`) to know the new page has arrived.

## How

- `from selenium.webdriver.common.by import By`; `from selenium.webdriver.support.ui import WebDriverWait`; `from selenium.webdriver.support import expected_conditions as EC`.
- `driver.find_element(By.NAME, "message").send_keys("Hi")`; `.click()`; `.clear()`; `.text`; `.get_attribute("value")`.
- `WebDriverWait(driver, 5).until(EC.text_to_be_present_in_element((By.CSS_SELECTOR, "[data-testid=count]"), "1 entries"))`.
- `WebDriverWait(driver, 5).until(lambda d: ...)` for any condition.
- Prefer id, name and data-testid; XPath by visible text when needed; never absolute paths.
- After a page change, find elements again.

## Common mistakes

**`time.sleep` to wait for the page.** Slow and still flaky. Wait for the condition you need.

**Implicit and explicit waits together.** Timeouts add up in surprising ways, and absence checks become slow. Pick explicit waits.

**Locators copied from the browser's "Copy XPath".** They are absolute paths that break with any layout change. Write locators from ids, names and visible text.

**Reusing an element after the page reloaded.** It raises StaleElementReferenceException. Find it again.

## Key points

- `find_element` raises when nothing matches; `find_elements` returns a list.
- Stable locators: id, name, data-testid, visible text; never layout paths.
- Selenium waits only for page load: use `WebDriverWait` with expected conditions for everything else.
- No sleeps, no implicit waits mixed with explicit ones.
- Elements go stale when the page changes: find them again.
