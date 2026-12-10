# Escape output

Make sure HTML typed into a message is shown as text and never run, and test it.

## Hints

- Flask templates already escape every {{ value }}. Your job is to prove it with a test and to avoid anything that turns escaping off, such as the |safe filter or Markup().
- Write a unittest test case whose setUp points app.config["DATABASE"] at a fresh temporary file and creates a test client.
- Post a message whose text is <script>alert('x')</script>, fetch its page, and assert that &lt;script&gt; is in the HTML and <script> is not. Do the same for a subject on the list page.

## Explanation

If a board showed raw HTML from its users, anyone could post a script that runs in every reader's browser. Jinja's automatic escaping prevents that, and the test makes sure nobody switches it off by accident later. Using a temporary database in setUp keeps the tests from touching your real board.db.

## Checklist

- Make sure HTML typed into a message is shown as text and never run, and test it
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
- pytest passes on a fresh clone
