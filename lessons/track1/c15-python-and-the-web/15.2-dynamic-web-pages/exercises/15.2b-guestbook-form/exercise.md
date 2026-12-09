# Guestbook form

A page with a form where visitors enter their name, showing all names entered so far.

## Hints

- The same route can handle both showing the page (GET) and receiving the form (POST): add methods=['GET', 'POST'].
- Read the submitted value with request.form.get('name'), add it to a list, then redirect back to the page.
- Build the page with render_template_string and a {% for %} loop; Flask escapes {{ name }} for you.

## Explanation

A form with method='post' sends its fields to the same address, where request.method tells you it is a submission. Redirecting after the POST means that refreshing the page shows the list instead of asking to send the form again. The list lives in memory, so it disappears when the server stops; chapter 13's SQLite is the fix.
