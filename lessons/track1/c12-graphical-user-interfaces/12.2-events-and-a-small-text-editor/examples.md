# Examples for 12.2

## Worked example: Reacting to clicks and the Enter key

bind connects an event name such as "<Button-1>" or "<Return>" to a function. Unlike a button's command, a bound function receives an event object with details such as the mouse position or the key.

## Example 1: A tiny editor with keyboard shortcuts

Run it on your own computer. The handlers accept an optional `event` so the same function works for a button (no event) and a key binding (with an event). The Frame groups the top row, which uses `pack(side="left")` inside it.

## Example 2: The editor's file logic, tested on its own

A missing file opens as an empty document instead of crashing. Saving and loading round-trip the text exactly, accents and symbols included, so the editor's buttons only need to move text between these functions and the Text widget.
