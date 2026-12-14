# Write the page object

Write GuestbookPage for the guestbook, with locators for the fields, the button, the count, the entries and the alert, and with sign() waiting for the new page before it returns. Add a guestbook fixture that returns the page already opened, then port your four tests from A10C.2a to it: no test should contain a locator or a wait.

## Hints

- Keep the old <html> element before clicking, then WebDriverWait(...).until(EC.staleness_of(old)).
- open() can return self, so the fixture is a single line: return GuestbookPage(driver, base_url).open().
- error() returns None when there is no alert: find_elements and an empty list make that easy without waiting.

## Explanation

The tests now read as behaviours, with no HTML or timing in them, and the one place that knows about the page also knows how long to wait for it. Waiting for staleness rather than for a specific result means sign() works for success and refusal alike; the test then checks which one happened.

## Checklist

- GuestbookPage holds every locator and sign() waits for the new page
- A guestbook fixture returns the opened page
- The four tests from A10C.2a pass with no locators or waits in them
