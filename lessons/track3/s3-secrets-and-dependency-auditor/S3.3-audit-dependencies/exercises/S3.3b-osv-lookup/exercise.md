# OSV lookup

Query the OSV batch API, cache responses, and report each vulnerable package with its advisory and the first fixed version. Test against a saved response.

## Hints

- The OSV batch endpoint, POST /v1/querybatch, takes a list of {package: {name, ecosystem: 'PyPI'}, version} queries and returns, for each, the ids of matching vulnerabilities. Details such as the summary and fixed versions come from GET /v1/vulns/{id}.
- The fixed version lives in affected[].ranges[].events[], in the event that has a 'fixed' key. Match the affected entry by ecosystem and normalised package name.
- Cache the detail responses in a JSON file keyed by vulnerability id, and make the base URL a parameter so your tests can point the client at a local http.server that serves saved fake responses.

## Explanation

This builds on S3.3a. One batch request covers every dependency, and details are fetched once per advisory and cached, so repeated CI runs stay fast and polite to the API. In production the client talks to https://api.osv.dev; the tests use a local server with fake data so they run offline and never depend on real advisories changing. A common mistake is reading the first fixed version from the wrong affected entry when an advisory covers several packages.

## Checklist

- Query the OSV batch API, cache responses, and report each vulnerable package with its advisory and the first fixed version
- One batch request covers every package, and advisory details are cached
- Each finding shows the advisory and the first fixed version, or says there's no fix yet
- Test against a saved response
- pytest passes on a fresh clone
- The code is split into functions with clear names, and has no leftover debug prints
