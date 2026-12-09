# Events and a small text editor

Responding to events and key presses, using the Text widget, and building a tiny editor that loads and saves a file.

## Idea

GUI programs are **event-driven**. Instead of running top to bottom, they wait, and when something happens (a click, a key press, the window being resized) Tkinter calls the function you connected to that **event**. Buttons use `command=`, but any widget can react to any event with `widget.bind("<Event>", handler)`. The handler receives an **event object** describing what happened: where the mouse was, which key was pressed.

Event names use angle brackets: `"<Button-1>"` is a left click, `"<Return>"` the Enter key, `"<Key>"` any key, `"<Control-s>"` Ctrl+S. `event.keysym` gives a readable key name and `event.x`, `event.y` the mouse position inside the widget.

The **Text** widget is a multi-line editor. Its positions are written as `"line.column"` strings, with lines counted from 1: `"1.0"` is the very start and `"end"` the end. `text.get("1.0", "end-1c")` reads everything (minus the final newline Tkinter always adds), `text.delete("1.0", "end")` clears it, and `text.insert("1.0", content)` fills it. With a few buttons and the file functions from chapter 11, that is enough for a small editor.

## How

- `widget.bind("<Return>", handler)`; the handler takes one parameter, the event.
- Common events: `<Button-1>`, `<Double-Button-1>`, `<Key>`, `<Return>`, `<Control-s>`, `<Configure>` (resize).
- `event.keysym`, `event.char`, `event.x`, `event.y`, `event.widget`.
- Text widget: `get("1.0", "end-1c")`, `delete("1.0", "end")`, `insert("1.0", text)`.
- `window.bind(...)` reacts wherever the focus is in the window.
- Keep file reading and writing in plain functions; the handlers just call them.

## Common mistakes

**A handler with no parameter.** `bind` always passes an event, so `def on_save():` raises a TypeError. Give it `event=None`.

**Reading a Text widget with `get()` and no positions.** It needs a range: `get("1.0", "end-1c")`.

**Counting lines from 0.** Text positions start at line 1: `"1.0"` is the first character.

**Long work inside a handler.** The window freezes until it returns. Keep handlers quick.

## Key points

- GUIs wait for events and call your handlers; `bind` connects any event to a function.
- Handlers receive an event object with details like `keysym` and mouse position.
- Text positions are `"line.column"` strings starting at `"1.0"`; `"end-1c"` skips the final newline.
- Plain functions for file work keep the GUI layer thin and testable.
