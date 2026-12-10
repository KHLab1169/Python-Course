# Fix a flaky test

A test fills "form > label:nth-child(1) > input", clicks "button", calls time.sleep(1), then checks assert page.inner_text("ul li:first-child") == "Ada: Hi". It fails now and then on a slow machine. Rewrite it so it checks the same thing and never needs to sleep.

## Hints

- List the three causes first: a CSS path that depends on the layout, a fixed sleep, and a plain assert that reads the page once.
- Replace each CSS selector with what a user sees: the label text of each field and the name on the button.
- Replace sleep() and the assert with one expect(...).to_have_text(...). It waits up to 5 seconds, but only as long as the page needs.

## Explanation

sleep(1) is a guess: too short on a slow CI machine, and wasted time on a fast one. expect() retries until the condition is true, so the test is both faster and steadier. The CSS path broke whenever someone added a field above Name; the label locator only breaks if the label itself changes, and then the test should fail.

## Checklist

- A test fills "form > label:nth-child(1) > input", clicks "button", calls time.sleep(1)
- Checks assert page.inner_text("ul li:first-child") == "Ada: Hi"
- It fails now and
- On a slow machine
- Rewrite it so it checks the same thing and never needs to sleep
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
