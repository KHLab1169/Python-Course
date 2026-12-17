# Folders

Create a real folder for each directory element and put its pages inside it.

Read `website.xml` and start in the folder `public`.

## Hints

- Write a recursive function build(element, folder). It looks at the element's direct children one by one.
- A <page> child becomes folder / name.html. A <directory> child becomes a new subfolder, and you call build again with that child and the subfolder.
- Create each folder with mkdir(parents=True, exist_ok=True) before writing files into it. Start with build(root, Path('public')).

## Explanation

The recursion follows the shape of the XML: each call handles one level, and nested directories are handled by the same function. Folders of any depth work with no extra code. Looping over child elements directly (not with iter) is what keeps each page in its own folder.

## Checklist

- Create a real folder for each directory element and put its pages inside it
- Each directory element becomes a folder, nested as deep as the XML
- Running it twice doesn't fail on folders that already exist
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
