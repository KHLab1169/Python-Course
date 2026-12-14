# Sign the guestbook with explicit waits

Write test_guestbook.py for the guestbook from A10C.1: signing twice shows both entries in order and "2 entries"; an empty name is refused with the alert; a message of 201 characters is refused while one of exactly 200 is accepted; and an entry's text is shown as text, so a message containing <b>bold</b> appears with its angle brackets. Use only explicit waits, and stable locators.

## Hints

- Put signing in one helper (find the fields by name, the button by its text), and wait after each submit for the change you expect.
- For the second entry, wait for "2 entries" before reading the list: reading it straight after the click can see the old page.
- Check the limit from both sides, as two tests: 200 characters accepted, 201 refused. They expect different things, so they don't share a table.
- The message with <b>bold</b> should appear as the characters <b>bold</b>, and there must be no <b> element inside the list item.

## Explanation

Each test waits for exactly the change its action causes, so it is as fast as the app allows and never flaky from timing. The 200/201 pair pins the limit from both sides. The last test checks escaping: Jinja turns < into &lt;, so a visitor's HTML is shown, never run, which is what stops someone from injecting scripts into the page.

## Checklist

- Signing twice shows both entries in order and "2 entries"
- Empty name refused with the alert text; 200 characters accepted and 201 refused
- HTML in a message is shown as text, with no element created
- Only explicit waits; locators by name, data-testid, aria-label or visible text
