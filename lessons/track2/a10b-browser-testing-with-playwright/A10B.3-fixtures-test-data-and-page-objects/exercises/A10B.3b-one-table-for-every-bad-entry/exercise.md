# One table for every bad entry

Parametrize the refusals (no name, no message, only spaces, 201 characters) and check that nothing is saved. Test the 200-character edge, and prove that HTML typed into a message is shown as text and never run.

## Hints

- One parametrized test takes (name, message, error). Use pytest.param(..., id="no-name") so each case has a readable name in the output.
- Test both sides of the limit: 201 characters is refused and 200 is accepted. Off-by-one mistakes live exactly there.
- For the HTML case, type a message like <img src=x onerror=...>. If the page escapes it, the text shows, there is no img element, and the onerror code never runs.

## Explanation

Each refusal also checks that nothing was saved, because showing an error while storing the bad entry is a real and common bug. The HTML test is a basic cross-site scripting check: the page uses Jinja's escaping, and this test fails loudly if someone ever switches it off with |safe. A common miss is testing only the refused side of a limit.

## Checklist

- Parametrize the refusals (no name, no message, only spaces, 201 characters) and check that nothing is saved
- Test the 200-character edge, and prove that HTML typed into a message is shown as text and never run
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
