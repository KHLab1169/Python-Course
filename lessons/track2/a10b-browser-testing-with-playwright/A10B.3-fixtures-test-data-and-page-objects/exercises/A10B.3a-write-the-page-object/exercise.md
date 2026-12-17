# Write the page object

Extend GuestbookPage with locators for the Name and Message fields, the count and the error alert. Add a guestbook_page fixture to conftest.py, then port your lesson 2 tests to it and add a missing-message test.

Keep the methods `open()` and `sign(name, message)` of `GuestbookPage(page)`.

## Hints

- Create every locator once in __init__. Locators are lazy, so it is fine to make them before the page has even loaded.
- A fixture can return the page object already opened: return GuestbookPage(page).open(). The open() method returns self to make that possible.
- Put the fixture in conftest.py so every test file can use it without importing it.

## Explanation

The tests now read as a list of behaviours, with no HTML in them. Keep assertions out of the page object: if it checked things too, a failure would point into the page object instead of at the test that cares. The fixture in conftest.py is found by name, which is why the test files never import it.

## Checklist

- Extend GuestbookPage with locators for the Name and Message fields, the count and the error alert
- Every locator is made once, in GuestbookPage.__init__
- The page object has no assertions; the tests do all the checking
- Add a guestbook_page fixture to conftest.py
- Port your lesson 2 tests to it and add a missing-message test
- The code is split into functions with clear names, and has no leftover debug prints
