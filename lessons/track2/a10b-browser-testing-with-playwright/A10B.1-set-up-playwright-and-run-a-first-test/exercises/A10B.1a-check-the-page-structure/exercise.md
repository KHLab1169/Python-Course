# Check the page structure

Using the guestbook from the worked example, write three tests: the h1 heading is visible; the Name and Message fields are editable and the Sign button is enabled; and no error alert shows on a first visit.

## Hints

- Copy guestbook.py and conftest.py from the worked example next to a new test file. Every test starts with page.goto("/").
- get_by_role("heading", name="Guestbook", level=1) finds the h1 only. get_by_label("Name") finds the input that the <label> wraps.
- expect() has a matcher for each check: to_be_visible, to_be_editable, to_be_enabled. To check that something is absent, use to_have_count(0).

## Explanation

Each test checks one thing a visitor needs, so a failure names the problem. Checking for absence with to_have_count(0) is safer than not to_be_visible(), which also passes when the alert exists but is hidden. A common miss is to_be_visible() on the fields: a disabled field is visible too, and to_be_editable() catches that.

## Checklist

- Using the guestbook from the worked example, write three tests: the h1 heading is visible; the Name and Message fields are editable and the Sign button is enabled; and no error alert shows on a first visit
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
