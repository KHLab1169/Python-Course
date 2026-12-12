# Port three Playwright tests

Example 2 shows three tests from a Playwright suite for the guestbook (A10B). Port them to Selenium, keeping what each one checks, and run them in both Chrome and Firefox with a parametrized driver fixture.

## Hints

- Every expect() is a wait in Playwright. In Selenium, wait for the page change after each click, then assert.
- get_by_label has no direct equivalent: use the field's name attribute, or an XPath on the label text.
- The third test seeds data through the API: Selenium has no request client, so use urllib.request (or requests) to POST the JSON, then open the page.
- to_have_count(0) becomes find_elements(...) == [] after the new page has loaded.

## Explanation

The ported tests check the same things, but every implicit Playwright wait had to become an explicit one, which is the main cost of Selenium. Seeding through the API stays the fastest door to test data with either tool. Running the suite in two browsers is one parametrized fixture: the tests don't change.

## Checklist

- All three tests ported and checking the same things
- An explicit wait after every page change; no sleeps
- The API test seeds its entry with an HTTP request, not through the form
- The suite passes in Chrome and Firefox through a parametrized driver fixture
