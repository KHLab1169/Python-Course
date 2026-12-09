# Examples for A10B.2

## Worked example: Locators that read like the page

Prefer role, then label, then text; use a test id when nothing a user sees is stable. A locator is a description that is searched again each time you use it, so it survives the page reloading. If a locator matches more than one element, actions like click() refuse to guess and raise an error (strict mode).

## Example 1: Locators, filtering and strictness

Filtering the list items by text scoped the search to one row, so only that row's Remove button was used. Asking to click "the" Remove button when two exist raised a strict mode violation instead of silently clicking the first one, which is the kind of mistake that makes tests pass for the wrong reason.

## Example 2: Assertions that wait for slow pages

Reading the text once caught the page mid-save, so a plain `assert` would have failed or, worse, passed by luck. `expect` kept retrying until the text matched about 1.2 seconds later, with no sleep in the test. A genuinely wrong expectation still fails after its timeout, with a clear message.
