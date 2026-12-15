# Refresh the list

Show the files in the local shared folder in the listbox and refresh it after a fetch.

## Hints

- Remember the shared folder as a Path in __init__, so other methods can read it.
- Write a refresh method that empties the listbox with delete(0, "end") and inserts the name of every file in the folder.
- Call refresh once when the window opens and again after every successful fetch, instead of inserting the fetched name yourself.

## Explanation

Reading the folder each time keeps the list honest: it shows what you really have, including files you copied in by hand. Doing all the list-building in one method means there is only one place to change if you later want sizes or dates. Sorting the paths gives a stable, alphabetical order, so files do not jump around between refreshes.

## Checklist

- Show the files in the local shared folder in the listbox and refresh it after a fetch
- The list shows the files really in the folder, sorted, when the window opens
- After a successful fetch the list is rebuilt from the folder
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
