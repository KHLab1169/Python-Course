# Make the suite safe in parallel

Needs: pip install pytest pytest-xdist

A small export module has three functions: export_csv(rows, path) writes rows to a CSV file, next_invoice_number() returns 1, 2, 3 … from a module-level counter, and serve_report(text, port) starts a tiny HTTP server in a thread on the given port and returns it. Its first suite passes with plain pytest and fails at random under pytest -n auto, because:

- every test writes to "export.csv" in the working folder;
- one test assumes next_invoice_number() starts at 1 because another test reset it;
- two tests start a server on port 8765.

Write the module and that suite, see it fail under -n 4 (run it a few times), then fix the tests, and the module where needed, so the suite passes under -n auto every time and still passes in plain order.

## Hints

- Give each test its own file with tmp_path.
- Make the counter something a test can own: a class InvoiceNumbers with a next() method, created by a fixture, instead of a module-level variable.
- Port 0 asks the system for any free port; read the real one from server.server_address[1].
- Run pytest -n 4 -p no:randomly several times, and also pytest -n 4 --count 5 if pytest-repeat is installed, to be sure.

## Explanation

Each problem was a test depending on something outside itself: a shared file, a shared counter, a shared port. Replacing them with a temporary folder, a fixture-owned object and a system-chosen port made every test independent, which is exactly what lets xdist run them anywhere, in any order. The change to InvoiceNumbers also improved the module, since code that keeps hidden global state is harder to use, not only harder to test.

## Checklist

- No test writes to the working folder; each uses tmp_path
- The invoice counter is owned by a fixture, not a module-level variable
- Servers start on port 0, and tests read the real port
- pytest -n auto passes on several runs in a row, and plain pytest still passes
