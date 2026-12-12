# Examples for A10C.4

## Worked example: One suite in Chrome and Firefox

The `driver` fixture has two params, so every test ran once per browser, and the ids say which. Selenium Manager found a driver for each installed browser. Nothing in the tests mentions a browser: the same waits and locators work in both.

## Example 1: A select, a time input and a hover

`Select` chose the day by its visible text. The time inputs were filled with JavaScript, because typing into them depends on the browser's locale. `ActionChains` hovered over the help text, which showed its hint through CSS. After submitting, the explicit wait for the table row did what Playwright's `expect` would have done automatically.

## Example 2: Three Playwright tests to port

Exercise A10C.4a ports these to Selenium. Every `expect(...)` here waits by itself, and `page.request` sends HTTP from the test; notice where each one will need an explicit wait or a plain HTTP request instead.
