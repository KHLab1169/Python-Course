# Selenium and Playwright side by side

Translate between the two tools: waiting, locators, assertions, fixtures and browsers. Run one suite in Chrome and Firefox, use Select, ActionChains and JavaScript where Selenium needs them, know what Selenium Grid is for, and decide which tool fits a project.

## Idea

Both tools drive real browsers and both work well with pytest. They differ in what they do for you.

**Waiting.** Playwright's actions wait for their element, and `expect(...)` retries until it passes. Selenium waits only for page loads; every other change needs a `WebDriverWait`.

**Locators.** Playwright finds things by role, label, text and test id. Selenium uses `By.ID`, `NAME`, `CSS_SELECTOR` and `XPATH`, and reaches visible text through XPath.

**Assertions.** Playwright's `expect(locator).to_have_text(...)` retries; in Selenium you wait explicitly and then use a plain `assert`.

**Browsers.** pytest-playwright gives each test a fresh context and runs its own Chromium, Firefox and WebKit builds. Selenium drives the browsers installed on the machine, through their drivers, from a `driver` fixture you write.

**Debugging and languages.** Playwright has the trace viewer and codegen; Selenium has screenshots, the page source and browser logs. Playwright supports Python, JavaScript, Java and .NET; Selenium those and more, including Ruby.

**Why Selenium is still everywhere.** It has been the standard since long before Playwright, it is a W3C protocol that browser makers implement themselves, it runs the real browsers your users have (including Safari on macOS), and **Selenium Grid** spreads tests over many machines and browsers: `webdriver.Remote(command_executor="http://grid:4444", options=options)` sends the same commands to a browser on another computer. Large companies have years of Selenium tests, and cloud testing services speak WebDriver. Playwright is often quicker to write and less flaky by default; new projects increasingly choose it.

**Cross-browser runs.** A parametrized `driver` fixture (A8B.1) runs every test in Chrome and Firefox: `@pytest.fixture(params=["chrome", "firefox"])`. Selenium Manager fetches chromedriver and geckodriver as needed.

**Things Selenium does through helpers.** A `<select>` is driven with `Select(element).select_by_visible_text("Tue")`. Hover, drag and keyboard chords go through `ActionChains(driver).move_to_element(el).perform()`. When an input is hard to type into, such as `<input type="time">`, whose format depends on the browser's locale, `driver.execute_script("arguments[0].value = arguments[1]", el, "09:00")` sets it directly. Use JavaScript sparingly: a real user can't do it, so it can hide a real problem.

**Reading an existing suite.** When you join a team with a Selenium suite, find its driver fixture and its waits first; most of the suite's flakiness and speed problems live there. Then look for page objects, and for `time.sleep` and `implicitly_wait`, the usual sources of trouble.

## How

- Waiting: Playwright `expect(loc).to_have_text("x")` ≈ Selenium `WebDriverWait(d, 5).until(EC.text_to_be_present_in_element(loc, "x"))`.
- Locators: `page.get_by_label("Name")` ≈ `find_element(By.NAME, "name")` or `By.XPATH, "//label[contains(., 'Name')]//input"`.
- Two browsers: `@pytest.fixture(params=["chrome", "firefox"])`, then `webdriver.Chrome(...)` or `webdriver.Firefox(...)`; Firefox headless is `options.add_argument("-headless")`.
- `from selenium.webdriver.support.ui import Select`; `Select(el).select_by_visible_text("Tue")`.
- `ActionChains(driver).move_to_element(el).click().perform()`.
- `driver.execute_script("arguments[0].value = arguments[1]", el, value)` for inputs that are hard to type into.
- Grid: `webdriver.Remote(command_executor=url, options=options)`.

## Common mistakes

**Translating Playwright tests line by line.** The Playwright version waits implicitly at every step; a literal Selenium copy doesn't wait at all. Add a wait wherever the page changes.

**Typing into a time or date input.** The keys a browser expects depend on its locale, so the test passes on one machine and fails on another. Set the value with JavaScript, or test that logic through the API.

**Choosing a tool by fashion.** Use the one your team already runs well; switching tools costs more than it saves unless the current suite is failing you.

## Key points

- Playwright waits for you; in Selenium every page change needs an explicit wait.
- A parametrized driver fixture runs the suite in several browsers.
- `Select`, `ActionChains` and `execute_script` cover what plain clicks can't.
- Grid runs the same tests on remote browsers; it's why many large suites stay on Selenium.
