# Key echo

A window that shows the last key the user pressed.

## Hints

- Bind the "<Key>" event on the window itself so it fires whichever widget has focus.
- The handler receives an event. event.keysym is the key's name, such as a, Return or Left.
- Show the name by changing a label's text inside the handler.

## Explanation

event.keysym gives readable names even for keys that type nothing, such as Shift or arrows; event.char holds the typed character and is empty for those keys. If nothing happens, click the window first so it has keyboard focus.
