# Read it

Use ElementTree to print every page's name and title.

Read the file `website.xml` from P3.1a, and print one line for each page.

## Hints

- ET.parse('website.xml') reads the file; .getroot() gives you the <website> element.
- root.iter('page') walks the whole tree and finds pages at any depth, including inside directories.
- Read the attributes with page.get('name') and page.get('title').

## Explanation

iter() searches the whole tree, while looping over root only sees its direct children and would miss the pages inside the directory. get() returns None for a missing attribute instead of crashing, which is handy for optional attributes.

## Checklist

- Use ElementTree to print every page's name and title
- Pages inside directory elements are printed too
- A page without a title attribute doesn't crash the program
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
