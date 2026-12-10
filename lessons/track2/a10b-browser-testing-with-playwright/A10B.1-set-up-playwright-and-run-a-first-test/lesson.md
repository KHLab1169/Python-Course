# Set up Playwright and run a first test

Install pytest-playwright and Chromium, start the app under test from a conftest.py fixture, and write tests with the page fixture and expect(). Watch a run with --headed --slowmo 500, and record clicks with playwright codegen. Run everything in this module on your own computer: the in-app editor cannot start a browser.

## Idea

Unit tests check functions; **end-to-end** (E2E) browser tests check what a user actually experiences: the page loads, the form accepts input, the button does the right thing, the error message appears. **Playwright** drives real browsers (Chromium, Firefox, WebKit) from Python, and the **pytest-playwright** plugin plugs it into pytest: a test simply asks for the `page` fixture and receives a fresh browser tab, isolated from every other test.

The setup has three parts. Install the tools (`pip install pytest-playwright`, then `playwright install chromium` to download the browser). Make sure the **app under test** is running: rather than starting it by hand, a session-scoped fixture in `conftest.py` starts the server in a background thread, waits until it answers, yields its URL and shuts it down afterwards. Then write tests that navigate with `page.goto(url)`, act like a user (`fill`, `click`) and check results with `expect(...)`.

Tests run **headless** (no visible window) by default, which is what CI needs. While writing a test, `pytest --headed --slowmo 500` shows the browser and slows each action so you can watch, and `playwright codegen URL` records your clicks as test code to get started.

## How

- `pip install pytest-playwright` then `playwright install chromium`.
- A session fixture in `conftest.py` starts the app (a thread with `make_server`, or a subprocess) and yields its base URL.
- `def test_x(page, live_server): page.goto(live_server)`.
- Act: `page.get_by_label("Name").fill("Ada")`, `page.get_by_role("button", name="Sign").click()`.
- Assert: `expect(page.get_by_role("heading")).to_have_text("...")`.
- Watch: `pytest --headed --slowmo 500`; record: `playwright codegen http://127.0.0.1:5000`.

## Common mistakes

**Starting the app by hand before each test run.** Forgotten or stale servers cause confusing failures. Start it from a fixture.

**Forgetting `playwright install chromium`.** The tests fail with "Executable doesn't exist". Install the browser once per machine and in CI.

**Debugging headless failures blind.** Run with `--headed --slowmo 500` to watch.

## Key points

- E2E tests check what users see, in a real browser.
- pytest-playwright's `page` fixture gives each test a fresh tab.
- Start the app under test from a session fixture in `conftest.py`.
- Headless for CI; `--headed`, `--slowmo` and `codegen` while writing tests.
