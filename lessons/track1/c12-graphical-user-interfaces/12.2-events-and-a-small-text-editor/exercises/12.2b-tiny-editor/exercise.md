# Tiny editor

A window with a file name entry, Load and Save buttons and a text area that loads and saves the named file.

## Hints

- Write load_file(path) and save_file(path, text) as plain functions first; they are just the file code from chapter 11.
- The Text widget's content is text.get("1.0", "end-1c"): from line 1, character 0, to the end minus the extra newline Tkinter adds. Clear it with text.delete("1.0", "end") and fill it with text.insert("1.0", ...).
- Wrap loading in try/except OSError and show problems with tkinter.messagebox.showerror so a missing file does not crash the editor.

## Explanation

The two file functions are ordinary code you can test on their own, and the buttons just pass text between them and the widgets. "end-1c" matters: plain "end" includes a newline that Tkinter always keeps at the end, so every save would add one more blank line. Catching OSError covers missing files, missing folders and permission problems in one place.
