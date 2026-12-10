# API testing in the same suite

Use Playwright's APIRequestContext to call JSON endpoints without a browser: status codes, bodies and error messages. Seed data through the API so browser tests start fast, and use the API to confirm what the browser did.

## Idea

Most web apps expose a **JSON API** next to their pages, and the same Playwright test suite can test it. `APIRequestContext` (the `playwright.request.new_context(base_url=...)` object, often wrapped in an `api` fixture) sends HTTP requests without a browser: `api.get("/api/items")`, `api.post("/api/items", data={...})`. Responses offer `status`, `ok`, `json()` and `text()`, and Playwright provides `expect(response).to_be_ok()`.

API tests are fast and precise, so they are the right place to check **contracts**: status codes (201 on create, 400 or 422 on invalid input, 404 for unknown ids, 409 for conflicts), the shape of response bodies, and the wording of error messages that the UI will show. They also make excellent **setup**: seed data through the API, then open the page and check that the UI displays it, which tests the integration without clicking through forms.

Combining the two catches a whole class of bugs that neither finds alone: the API accepts something the UI never sends, or the UI shows something the API never returned. A good rule: every API endpoint gets direct tests for success and each documented error, and each user journey gets one browser test.

## How

- Fixture: `ctx = playwright.request.new_context(base_url=live_server)`; `yield ctx`; `ctx.dispose()`.
- `r = api.post("/api/x", data={...})` sends JSON; `r.status`, `r.json()`.
- Test each documented status: success, validation errors, not found, conflict.
- Seed data with the API, then verify the page in the browser.
- Keep API tests separate from browser tests so they can run quickly on their own.

## Common mistakes

**Testing every validation rule through the browser.** Slow. Test rules via the API or unit tests; keep one UI test for the error display.

**Checking only status codes.** Also check the body and error messages the UI depends on.

**Forgetting `dispose()` on request contexts.** Connections pile up. Clean up in the fixture.

## Key points

- `APIRequestContext` tests JSON endpoints in the same suite, without a browser.
- Check status codes, bodies and error messages for every documented case.
- Seed data through the API, then verify the UI.
- API tests for contracts, one browser test per journey.
