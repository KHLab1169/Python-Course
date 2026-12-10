# Status line

Add a status line that shows what the program is doing.

## Hints

- A tk.StringVar holds a value that a Label can display with textvariable=. Changing the variable changes the label.
- Put the label in a new row at the bottom with columnspan=3, sticky="ew", anchor="w" and relief="sunken" so it looks like a status bar.
- Set the status before the fetch and after it succeeds or fails. Call self.update_idletasks() after setting "Fetching..." so it is drawn before the slow call starts.

## Explanation

A status line tells people what the program is doing without interrupting them with pop-ups. Because the fetch still blocks the window, update_idletasks() is needed to draw the "Fetching..." text first; without it the label would jump straight from Ready to Fetched. That freeze is exactly what the next exercise removes.

## Checklist

- Add a status line that shows what the program is doing
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
