# Locators and web-first assertions

Find elements the way a user does, with get_by_role, get_by_label, get_by_text and get_by_test_id. Let expect() retry until the page is ready, and learn why time.sleep() and long CSS paths make tests flaky.

## Idea

How a test finds elements decides how fragile it is. CSS selectors like `#main > div:nth-child(3) button.btn-primary` break whenever the layout changes. Playwright's **user-facing locators** find elements the way a person would: `get_by_role("button", name="Save")` (the most robust, and it also checks accessibility), `get_by_label("Email")` for form fields, `get_by_text("Welcome back")`, `get_by_placeholder(...)`, and `get_by_test_id("cart-count")` for elements with no good text, using a `data-testid` attribute that exists only for tests.

A locator is a **description**, not an element: it is resolved fresh each time you act on it, so it survives re-renders. Locators can be **chained and filtered** to scope a search: `page.get_by_role("listitem").filter(has_text="Sencha").get_by_role("button", name="Remove")` finds the Remove button in the Sencha row only. If a locator matches several elements when one was expected, Playwright raises a "strict mode violation" instead of clicking the wrong one.

**Web-first assertions** wait for you. `expect(locator).to_have_text("3 items")` retries until the condition holds or a timeout (5 seconds by default) expires, so tests no longer need `time.sleep` for pages that update asynchronously. Never read a value once and compare it with plain `assert`; that checks a single moment and makes tests flaky.

## How

- Prefer `get_by_role(role, name=...)`, then `get_by_label`, `get_by_text`, `get_by_placeholder`, then `get_by_test_id`.
- Scope: `locator.filter(has_text=...)`, chaining `parent.get_by_role(...)`, `.nth(i)` as a last resort.
- `expect(loc).to_be_visible()`, `to_have_text`, `to_contain_text`, `to_have_count`, `to_have_value`, `to_be_disabled`.
- `expect(page).to_have_url(...)`, `to_have_title(...)`.
- No `time.sleep`; assertions auto-wait.

## Common mistakes

**Long CSS or XPath selectors.** They break with every layout change. Use roles, labels and text.

**`time.sleep` to wait for the page.** Slow and flaky. Use `expect`, which waits only as long as needed.

**`assert locator.text_content() == ...`.** Checks one instant. Use `expect(locator).to_have_text(...)`.

## Key points

- Locate elements like a user: role, label, text; test ids when nothing else fits.
- Locators are lazy descriptions; filter and chain them to scope searches.
- Strict mode refuses ambiguous matches.
- Web-first `expect` assertions retry, replacing sleeps.
