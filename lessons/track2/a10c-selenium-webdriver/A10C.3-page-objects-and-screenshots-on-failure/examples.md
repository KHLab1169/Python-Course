# Examples for A10C.3

## Worked example: A page object that waits for its own actions

`sign()` fills the form, clicks, and waits for the old page to go stale, so the tests never wait themselves. The tests read as a list of behaviours, and the locators live in one place: if the form changes, only `GuestbookPage` needs editing.

## Example 1: A screenshot and the HTML when a test fails

The hook wrapper stored each phase's report on the test, so the `driver` fixture could see that the call failed and save a screenshot and the page's HTML, named after the test, before quitting the browser. The passing test left nothing behind. Run with `-s` to see the fixture's message.
