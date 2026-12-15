# Sign the guestbook

Test that signing adds an entry with the right text and updates the count, that two entries keep their order, and that the form is empty again after signing.

## Hints

- Write a small sign(page, name, message) helper first: two fill() calls and a click(). Every test in this exercise uses it.
- Scope the entries to the list: page.get_by_role("list", name="Entries").get_by_role("listitem"). The ul has aria-label="Entries", which gives it that name.
- to_have_text() with a list checks every item, in order, and the count too. to_have_value("") checks what is typed in an input.

## Explanation

Passing a list to to_have_text() checks the exact entries in one assertion: an extra, missing or reordered entry all fail it. Each test starts from an empty guestbook because of the autouse fixture, so the order test can expect exactly two items. Checking that the form is empty is the kind of thing manual testers notice and automated suites forget.

## Checklist

- Test that signing adds an entry with the right text and updates the count, that two entries keep their order, and that the form is empty again after signing
- A sign() helper does the filling and clicking, and each test starts from an empty guestbook
- The order check passes a list to to_have_text(), so an extra or reordered entry fails
- The code is split into functions with clear names, and has no leftover debug prints
