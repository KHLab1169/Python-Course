# Fixtures, test data and page objects

Keep every test independent with an autouse reset fixture. Move locators into a page object, so a layout change means one edit instead of fifty. Cover every validation rule with parametrize, including HTML that must be shown as text and never run.

## Idea

Browser tests become a maintenance burden quickly unless they are organised. Three habits keep a suite healthy.

**Independent tests.** Every test must pass alone and in any order. The app's data therefore needs resetting before each test: an **autouse** fixture (`@pytest.fixture(autouse=True)`) that clears the in-memory store, truncates tables, or calls a test-only reset endpoint runs automatically for every test without being requested.

**Page objects.** Instead of scattering locators through every test, a class represents a page: it holds the locators as attributes and offers actions in the language of the app (`order_page.order("Assam", cups=2)`). Tests then read like requirements, and when the layout changes, one class changes instead of fifty tests. Keep assertions in the tests, or offer simple query methods; a page object that hides assertions makes failures harder to read.

**Data through the fastest door.** Arrange test data by calling the app's functions or API directly, and use the browser only for the behaviour under test. Clicking through three forms just to set up a fourth is slow and multiplies the places a test can break. Cover the important paths, not every combination: validation details belong in fast unit tests, and E2E tests prove the pieces work together.

## How

- `@pytest.fixture(autouse=True) def reset(): store.clear()` in `conftest.py`.
- Page object: `__init__(self, page)` stores locators; methods for user actions; a `goto()` method.
- A fixture that builds and opens the page object: `def order_page(page, live_server): ...`.
- Seed data through code or the API; test the behaviour through the UI.
- Unit-test the rules; E2E-test the journeys.

## Common mistakes

**Tests that depend on each other's data.** They fail when run alone or in another order. Reset before each test.

**Locators copied into every test.** One UI change breaks them all. Use page objects.

**Setting up data through the UI.** Slow and fragile. Seed through code or the API.

## Key points

- Reset state with an autouse fixture; every test stands alone.
- Page objects hold locators and user actions; tests keep the assertions.
- Seed data through the fastest door; test behaviour through the browser.
- E2E for journeys, unit tests for detailed rules.
