# Record, then clean up

Run the guestbook, record yourself signing it once with playwright codegen, then turn the recording into a clean test: a relative address, no extra clicks, and an expect() that checks the new entry.

## Hints

- Run python guestbook.py in one terminal and playwright codegen http://127.0.0.1:5000 in another. A browser opens and a window writes code as you click.
- Codegen writes a click() before every fill(). fill() focuses the field already, so those clicks can go. Replace the full address with "/" so base_url from conftest.py is used.
- Codegen records actions but almost never checks anything. Add an expect() on the new list item at the end, or the test passes even when signing is broken.

## Explanation

Codegen is a fast way to find locators, and it suggests the role and label locators this module teaches. A recording is not a test until it checks something, though, and it hard-codes the address of the server you recorded against. Clean it up every time.

## Checklist

- Run the guestbook, record yourself signing it once with playwright codegen
- Turn the recording into a clean test: a relative address, no extra clicks, and an expect() that checks the new entry
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
