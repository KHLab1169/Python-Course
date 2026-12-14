# Set up Selenium and run a first test

Install Selenium, let Selenium Manager fetch the browser driver, start a browser from a pytest fixture (headless by default), open a page and check what it shows, and quit the browser even when a test fails.

## Idea

**Selenium** drives a real browser through the **WebDriver** protocol, a W3C standard that Chrome, Firefox, Edge and Safari all implement. It is older than Playwright, and a great many existing test suites use it, so a tester is very likely to meet one at work. This chapter tests the same guestbook app as A10B, so you can compare the two tools directly.

**Setup is a pip install.** `pip install selenium` is all; you also need a browser installed. Each browser is controlled through a small **driver** program (chromedriver for Chrome, geckodriver for Firefox) that must match the browser's version. Since Selenium 4.6, **Selenium Manager** finds or downloads the right driver for you the first time you start a browser, so the old "download chromedriver and put it on your PATH" step is gone.

**A fixture owns the browser.** `webdriver.Chrome(options=...)` starts a browser and returns a driver object; `driver.quit()` closes it. Put both in a pytest fixture with `yield`, so the browser is closed even when a test fails. pytest-playwright gave you a `page` fixture; with Selenium you write the `driver` fixture yourself, which also means you decide its scope: a new browser per test is slower but fully isolated.

**Headless by default, headed to watch.** `options.add_argument("--headless=new")` runs Chrome without a window, which is what CI needs. Let an environment variable switch it off (`HEADED=1 pytest`) so you can watch a test when you're writing or debugging it.

**Opening and reading a page.** `driver.get(url)` loads a page and waits for its load event. `driver.title` is the page title, and `driver.find_element(By.TAG_NAME, "h1").text` the visible text of an element. Unlike Playwright, Selenium has no base URL: build full URLs from a `base_url` fixture.

## How

- `pip install selenium pytest flask`; have Chrome or Firefox installed.
- `options = webdriver.ChromeOptions()`; `options.add_argument("--headless=new")`; `driver = webdriver.Chrome(options=options)`.
- Fixture: `driver = webdriver.Chrome(...)`, `yield driver`, then `driver.quit()`.
- `driver.get(base_url + "/")`, `driver.title`, `driver.find_element(By.CSS_SELECTOR, "h1").text`.
- `from selenium.webdriver.common.by import By`.
- Watch a test: `HEADED=1 pytest -k title`.

## Common mistakes

**Calling `driver.close()` instead of `quit()`.** `close()` closes one window; the browser and its driver keep running and pile up. Use `quit()` in the fixture's teardown.

**Downloading drivers by hand.** A driver copied onto your PATH goes out of date with the next browser update and fails with "session not created". Let Selenium Manager handle it, unless your company network blocks downloads.

**Starting the browser at import time.** A module-level `driver = webdriver.Chrome()` starts a browser even when pytest only collects tests, and never quits it on failure. Use a fixture.

## Key points

- Selenium speaks the W3C WebDriver protocol; Selenium Manager fetches the matching driver.
- A `driver` fixture starts the browser, yields it, and always calls `quit()`.
- Headless in CI, headed (`HEADED=1`) when you want to watch.
- `driver.get`, `driver.title`, `find_element(By..., ...).text`.
