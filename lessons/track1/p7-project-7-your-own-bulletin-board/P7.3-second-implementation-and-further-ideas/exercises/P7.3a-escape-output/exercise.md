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
- A test posts <script> in a message and finds it escaped on the page
- The test uses a temporary database, and nothing in the templates uses |safe or Markup
- pytest passes on a fresh clone
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
