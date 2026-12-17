# Backups

Keep a timestamped backup each time a file is saved, and list the backups on the edit page.

Keep the backups in the folder `backups`, with the file name in the name of the backup. The password check from P6.3a stays.

## Hints

- Before writing the new text, copy the existing file (if there is one) into a backups folder with shutil.copy2.
- Make each backup name unique with a timestamp from datetime.now().strftime(...). Include microseconds (%f) so two quick saves do not overwrite each other.
- To list the backups for one file, use Path.glob with the file's name as a prefix and sort the names in reverse so the newest comes first. Pass the list to the template and loop over it with {% for %}.

## Explanation

Copying the old version just before each save gives you a simple history you can go back to by hand. The backups folder sits outside the editable folder, so nobody can edit or delete backups through the browser. Turning notes/day.txt into notes__day.txt keeps backups of files in different folders from clashing. A common mistake is backing up after writing, which saves the new text twice and loses the old one.

## Checklist

- Keep a timestamped backup each time a file is saved, and list the backups on the edit page
- Each save copies the old file into a backups folder outside the editable one, with a timestamp including microseconds
- The edit page lists only this file's backups
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
