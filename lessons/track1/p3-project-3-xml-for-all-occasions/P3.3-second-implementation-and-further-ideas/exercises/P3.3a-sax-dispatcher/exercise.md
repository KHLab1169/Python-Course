# SAX dispatcher

Rewrite the generator with xml.sax and a handler class that calls start_page, end_page and so on based on the tag name.

Read `website.xml` and write the same files in the folder `public`, as in P3.2b.

## Hints

- Make a Dispatcher class based on ContentHandler. In startElement, build a method name like 'start_' + name and look it up with getattr; if it is missing, call a default_start method instead. Do the same for endElement.
- In the site builder, keep a list of folders as a stack: start_directory appends a subfolder and end_directory pops it. start_page opens the output file and end_page closes it.
- Inside a page, every other tag (h1, p, em) is page content: default_start and default_end write it straight to the open file, and characters writes the text (escaped).

## Explanation

The dispatcher turns 'which tag is this?' into 'which method do I call?', so adding support for a new tag means adding one method. The folder stack works because XML is nested: the last folder opened is always the first to close. Forgetting to escape characters() would break pages that contain & or <.

## Checklist

- Rewrite the generator with xml.sax and a handler class that calls start_page, end_page and so on based on the tag name
- Tags without a start_ or end_ method go to the default methods instead of crashing
- The folder stack puts each page in the right folder, and the output matches the ElementTree version
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
