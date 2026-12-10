# Examples for A10B.1

## Worked example: The app under test and a first test

pytest-playwright gives every test a fresh page in a new browser context, so tests share no cookies or storage. Overriding the base_url fixture lets page.goto("/") work, and the server starts once per session on a free port. Add --headed --slowmo 500 to watch the browser. Run times vary.

## Example 1: A browser test from start to finish

The session fixture started the Flask app once in a background thread, and each test got a fresh browser page from pytest-playwright. The second test filled the form exactly as a person would, by label, and checked the confirmation by its role. pytest-playwright adds the browser name to each test id. Everything ran headless in a real Chromium.

## Example 2: The same steps as a script, to explore a page

Outside pytest, `sync_playwright` gives the same browser control in a plain script, which is handy for exploring a page before writing tests or for automating a chore. `set_content` loads HTML directly without a server. The screenshot shows what the headless browser saw.
