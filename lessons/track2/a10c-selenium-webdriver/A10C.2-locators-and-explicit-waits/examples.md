# Examples for A10C.2

## Worked example: Sign the guestbook and wait for the result

Submitting the form loads a new page, so each test waits for the change it expects before checking anything: the count to read "1 entries", or the alert to appear. The fields are found by their `name` attributes and the button by its visible text.

## Example 1: Content that arrives later, and a stale element

The list item is added by JavaScript half a second after the page loads. Looking for it straight away raised NoSuchElementException; an explicit wait found it as soon as it appeared. The heading found before the reload went stale: after any page change, find elements again.

## Example 2: A flaky test

It passed here, on a fast machine with an idle browser, which is exactly why it survived review. Exercise A10C.2b lists what makes it fragile and fixes it.
