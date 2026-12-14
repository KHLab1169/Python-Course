# A contact form that keeps its input

Build a contact page at /contact with three fields: name, email and message. A GET shows the empty form. A POST checks that the name isn't empty, that the email has text before an @ and a dot somewhere after it, and that the message is 10 to 500 characters long after stripping spaces. If anything is wrong, show the form again with status 400, every field still filled in, and a message next to each wrong field. If everything is right, flash "Thanks, NAME, we'll reply to EMAIL." and redirect to /, which shows the flashed message.

Use templates with a shared base.html, and write test_contact.py with Flask's test client: the empty form, each kind of wrong input, the input kept after an error, a good message redirecting, the flash shown once, and a name containing <script> shown as text.

## Hints

- request.form.get("email", "").strip() never raises, even when a field is missing.
- One email check that's good enough here: "@" in email, then the part after the last @ contains a dot and the part before it isn't empty.
- In a test, client.post(..., follow_redirects=True) follows the redirect and gives you the final page.
- Escaped text appears in r.text as &lt;script&gt;.

## Explanation

Keeping the input and putting each message next to its field is what makes a form usable; status 400 tells tests and tools that the request was refused. The redirect after a good POST means a refresh shows the home page again instead of sending the message a second time. The script test proves that the templates escape what visitors type: if someone later adds |safe to the template, the test fails.

## Checklist

- GET /contact shows an empty form; POST checks all three fields
- Errors come back with status 400, the input kept and one message per wrong field
- A good message is flashed and redirected to /
- test_contact.py covers wrong input, kept input, the redirect, the flash and escaping
