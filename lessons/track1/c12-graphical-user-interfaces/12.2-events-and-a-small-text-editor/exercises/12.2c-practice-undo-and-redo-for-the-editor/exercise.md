# Practice: Undo and redo for the editor

The text editor from this lesson keeps its text in a Text widget. Write the part behind the Edit menu's Undo and Redo, as a class that knows nothing about windows.

Specification: class Buffer.
- Buffer() starts with empty text; the attribute text holds the current text.
- type(s) adds s at the end. delete(n) removes the last n characters (all of them if n is larger).
- undo() goes back one change and returns True, or returns False if there is nothing to undo.
- redo() repeats the last undone change and returns True, or False if there is nothing to redo.
- Any new type or delete clears the redo history.

Example: type("hello"), type(" world"), undo() leaves text "hello"; redo() brings back "hello world".

## Hints

- Keep two lists: texts you can go back to (undo) and texts you can go forward to (redo).
- Every change pushes the current text onto the undo list and clears the redo list.
- undo moves the current text to the redo list and pops the undo list; redo does the opposite.

## Explanation

Two stacks are the classic undo design: going back pushes onto the redo stack, going forward pushes onto the undo stack, and a new edit clears the redo stack because that future can no longer be reached. Storing whole texts is simple and fine for small documents; real editors store the changes themselves (the command pattern) so they use less memory. The slice self.text[:-n] is a trap: with n = 0 it returns an empty string instead of the whole text.
