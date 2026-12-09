# First implementation

Load, edit and save a file through the browser.

## Idea

The first implementation has three pages. The **index** asks which file to edit. The **edit** page reads that file and shows its contents in a `<textarea>` inside a form, with the file name in a **hidden field** so it travels along when the form is submitted. The **save** page receives the new text and writes it back to the file.

The dangerous part is the file name, because it comes from the browser and anyone can change it. A request for `../../etc/passwd` would escape your folder. The fix is to work out where the path **really** points with `Path.resolve()` and check that it is still inside the allowed folder (`is_relative_to`) before reading or writing anything. Never trust a value just because your own form sent it: the person on the other end can send anything they like.

After saving, the usual pattern is to **redirect** back to the edit page instead of showing a page directly. That way, refreshing the browser does not submit the form again.

## How

- Index → edit (GET, `?file=name`) → save (POST, hidden `file` field plus `text`).
- `<input type="hidden" name="file" value="{{ name }}">` carries the name through the form.
- Check every path: `(BASE / name).resolve().is_relative_to(BASE.resolve())`.
- Refuse bad names with `abort(403)` (Forbidden) and missing files with `abort(404)`.
- After a successful POST, `return redirect(url_for("edit", file=name))`.

## Common mistakes

**Trusting the file name because your form sent it.** Anyone can send any value. Check every path.

**Checking the name with string tests like `".." in name`.** There are many tricks around that. Resolve and compare.

**Showing a page directly after POST.** A refresh resubmits the form. Redirect instead.

## Key points

- Three pages: choose a file, edit it in a form, save it.
- A hidden field carries the file name through the form.
- Resolve every path and check it stays inside the allowed folder.
- Redirect after a successful POST.
