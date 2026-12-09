# Examples for A10B.3

## Worked example: A page object and a fixture that opens it

The page object holds the locators and the steps; the tests hold the checks. When the form changes, you fix one file. The autouse empty_guestbook fixture in conftest.py runs before every test, so no test depends on another one having run first.

## Example 1: A page object, a reset fixture and readable tests

The tests read like requirements because the page object hides how elements are found. The autouse fixture emptied the list before every test, so "starts empty" passes even though an earlier test added tasks. The last test seeded data directly in the app, the fast door, and used the browser only to check the result.

## Example 2: A redesign breaks structural locators, not user-facing ones

After the redesign moved the button into a footer and changed its classes, the structural locator found nothing, so every test that copied it would fail. The role-based locator in the page object still found the button. And if the label itself changes one day, only `CheckoutPage` needs editing, not every test.
