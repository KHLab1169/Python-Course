# Navigation

Add a menu to every page linking to all pages in the site.

Start from your P3.2b or P3.3a program: it reads `website.xml` and writes the pages in the folder `public`. Use each page's title as the text of its link.

## Hints

- You need the list of all pages before writing the first one, so read the file twice: a quick first pass collects (path, title) pairs, the second pass writes the pages.
- ElementTree is the easiest way to do the first pass with a small recursive function, or you can write a tiny SAX handler.
- Links must be relative to the page being written. os.path.relpath(target, start=folder_of_current_page) gives the right '../' prefix.

## Explanation

Two passes keep each job simple: one finds out what exists, the other writes. Overriding only header() in a subclass reuses the whole builder. relpath is what makes the hiking page link to ../index.html while the home page links to interests/hiking.html; hard-coding absolute paths would break when you open the files from disk.

## Checklist

- Add a menu to every page linking to all pages in the site
- Every page has a menu linking to all pages
- The links are relative, so they work from pages in subfolders too
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
