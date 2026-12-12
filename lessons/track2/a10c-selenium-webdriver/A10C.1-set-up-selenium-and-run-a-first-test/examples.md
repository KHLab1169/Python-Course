# Examples for A10C.1

## Worked example: The app under test and a first Selenium test

The guestbook is the same app as in A10B. The `driver` fixture starts Chrome headless (or with a window when `HEADED=1` is set) and quits it after each test, even a failing one. Selenium has no base URL, so the tests build full addresses from `base_url`. The later lessons reuse `guestbook.py` and this `conftest.py`.

## Example 1: The same steps as a script

Outside pytest, the same calls drive a browser from a plain script, which is handy for exploring a page before writing tests. `try`/`finally` does the fixture's job of always quitting the browser. A `data:` URL loads HTML directly, without a server.
