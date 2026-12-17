# Edit and save

Add a save route that writes the textarea back to the file and confirms it.

The route is `/save`. It gets the fields `filename` and `text`, and the files are in the folder `files`.

## Hints

- The edit page needs its own form that posts to a new /save route. The textarea must have a name so its content is sent.
- The save route also needs to know which file to write. Put the file name in a hidden input inside the form: <input type="hidden" name="filename" value="{{ filename }}">.
- In save(), read request.form["filename"] and request.form["text"], write the text with write_text, and show the edit page again with a Saved message.

## Explanation

The hidden field carries the file name from the edit page to the save route, because each request to the server stands alone and remembers nothing about the previous one. url_for('save') builds the address from the function name, so links keep working if you rename a route. Browsers send line breaks as \r\n, which is why the text is cleaned before saving.

## Checklist

- Add a save route that writes the textarea back to the file and confirms it
- The edit form carries the file name in a hidden input and posts to /save
- After saving, the edit page shows the new text and a Saved message
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
