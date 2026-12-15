# Seed through the API, check in the browser

Create three entries through the API and check that the page lists them in order. Then sign in the browser and check that the API returns the new entry.

## Hints

- A test can ask for both fixtures: def test_x(api, page). They share the same base_url and the same running server.
- Seed with a loop of api.post() calls, then page.goto("/"). Build the expected list from the same data you seeded.
- When checking the browser's work through the API, wait for the page first (an expect() on the list). Otherwise the API call can run before the form has posted.

## Explanation

Seeding through the API keeps browser tests short and focused on what only a browser can show. Building the expected text from the seeded data means changing the data cannot break the check. The order matters in the second test: expect() waits for the page, and only then is the API asked.

## Checklist

- Create three entries through the API and check that the page lists them in order
- The expected list is built from the seeded data, not typed again
- The browser test waits for the new entry on the page before asking the API
- Then sign in the browser and check that the API returns the new entry
- The code is split into functions with clear names, and has no leftover debug prints
