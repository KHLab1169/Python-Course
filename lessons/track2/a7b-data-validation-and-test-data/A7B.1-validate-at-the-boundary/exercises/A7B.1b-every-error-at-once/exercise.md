# Every error at once

Write signup_errors(form). form is a dictionary from a signup form. Return a list of every problem, as strings of the form "field: problem", or an empty list if the form is valid. Check, in this order:

- email: a string with one @, something before it, and a dot somewhere after it, with no spaces. Otherwise "email: must be an address like name@example.com".
- age: a whole number (not True or False), otherwise "age: must be a whole number"; and from 13 to 120, otherwise "age: must be between 13 and 120".
- password: a string of at least 12 characters, otherwise "password: must be at least 12 characters"; and not the same as the email, ignoring case, otherwise "password: must not be the same as the email".
- Any other key is "name: unknown field", for each one in alphabetical order, after the others.

A missing field counts as invalid. Report at most one problem per field.

## Hints

- Start with errors = [], use form.get(...) so missing fields give None, and append a message for each problem you find.
- For one problem per field, use if/elif: check the type first, and only check the range or length when the type is right.
- re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email) describes the email rule. Unknown fields: sorted(set(form) - {"email", "age", "password"}).

## Explanation

Collecting messages into a list instead of raising at the first one means a person sees everything to fix in one go. The if/elif per field keeps the messages useful: there is no point saying an age is out of range when it isn't a number at all. Reporting unknown fields catches typos like "emial" and fields that shouldn't be there, such as "admin".
