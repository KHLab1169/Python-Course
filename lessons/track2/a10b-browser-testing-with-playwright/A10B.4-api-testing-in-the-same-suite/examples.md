# Examples for A10B.4

## Worked example: An api fixture and a first API test

The playwright fixture comes from pytest-playwright. playwright.request.new_context() makes an HTTP client that sends requests relative to base_url, with no browser at all, which is why API tests run in milliseconds. response.ok is True for any 2xx status; check response.status when the exact code matters.

## Example 1: API tests and API-seeded browser tests in one suite

The API tests check every documented status: 201 with the created task, 400 with the exact error text, 409 for a case-insensitive duplicate and 404 for an unknown id, all in milliseconds without a browser. The last test seeds through the API and then confirms in the browser that the page shows the data.

## Example 2: An API request and its response, step by step

`data=` with a dictionary was sent as a JSON body, and the response object exposes the status, headers and parsed JSON. `ok` is True for any 2xx status. No browser was launched at all, which is why API tests are so much faster than page tests.
