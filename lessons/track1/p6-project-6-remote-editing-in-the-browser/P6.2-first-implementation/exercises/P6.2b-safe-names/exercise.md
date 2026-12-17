# Safe names

Refuse file names that try to leave the allowed folder, such as ../secret.txt.

Both `/edit` and `/save` answer such a name with status 400.

## Hints

- A name like ../secret.txt climbs out of the files folder. Path.resolve() turns it into the real absolute path so you can check it.
- After resolving, use path.is_relative_to(FOLDER) to see whether it is still inside. Make FOLDER absolute too, with Path("files").resolve().
- Put the check in one helper function and call abort(400) when it fails. Call the helper in both edit and save, because anyone can change the hidden field.

## Explanation

Anything that arrives from a browser can be typed or changed by the person using it, including hidden fields. Resolving the path and checking it stays under the allowed folder blocks ../ tricks and absolute paths in one place. A common mistake is checking only for the text "..", which misses names like /etc/passwd and is easy to get wrong.

## Checklist

- Refuse file names that try to leave the allowed folder, such as ../secret.txt
- ../secret.txt and an absolute path are refused with 400, on both /edit and /save
- The check resolves the path and uses is_relative_to in one helper, not a string test for '..'
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
