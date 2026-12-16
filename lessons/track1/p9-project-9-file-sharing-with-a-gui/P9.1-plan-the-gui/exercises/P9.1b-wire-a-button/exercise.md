# Wire a button

Make the button add the entry's text to the listbox.

## Hints

- Write a function that reads the entry with query.get() and adds it to the list with files.insert("end", text).
- Pass the function to the button with command=add_file (no brackets). Clear the entry afterwards with query.delete(0, "end").
- To make Enter work too, bind the "<Return>" event on the entry. Bound functions receive an event argument, so wrap the call in a lambda that ignores it.

## Explanation

The button stores your function and calls it on every click, which is how GUI programs respond to people instead of running top to bottom. Ignoring blank text avoids empty rows in the list. Writing command=add_file() is the classic mistake: it calls the function once while building the window and gives the button its return value, None.

## Checklist

- Make the button add the entry's text to the listbox
- The button and the Enter key both add the text, and the entry is cleared afterwards
- Blank text adds nothing
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
