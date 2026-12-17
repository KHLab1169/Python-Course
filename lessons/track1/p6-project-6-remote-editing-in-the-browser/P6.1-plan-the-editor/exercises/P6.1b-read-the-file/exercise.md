# Read the file

When the form is submitted, show the file's content in a textarea.

The form posts the field `filename` to `/edit`, and the files are in the folder `files`.

## Hints

- Add a second route for /edit and allow POST with methods=["POST"]. The value typed in the form is in request.form["filename"].
- Build the path with pathlib: Path("files") / filename. Read it with read_text if it exists, otherwise start with an empty string.
- Use render_template_string with a template containing <textarea>{{ text }}</textarea> and pass text=... so Flask fills it in.

## Explanation

render_template_string replaces {{ text }} with the file's content and escapes characters like < and >, so a file containing HTML is shown as text instead of breaking the page. Keeping every file inside one folder makes the next step, checking file names, much easier. A common mistake is building the page with an f-string, which skips that escaping.

## Checklist

- When the form is submitted, show the file's content in a textarea
- The file is read from inside the files folder, and a name that doesn't exist gives an empty textarea
- The content goes through a template, so a file containing HTML shows as text
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
