# Basic converter

Write markup.py that reads a text file from standard input and prints an HTML page with an h1 title and p paragraphs.

## Hints

- Read everything with sys.stdin (it behaves like an open file) and reuse your blocks generator and emphasise function from P1.1.
- The first block becomes the title: put it inside <h1>. Every other block becomes a <p>. You can tell the first one apart with a flag variable or with enumerate.
- Escape each block with html.escape before adding <em> tags, otherwise your own tags would be escaped too. Run it with: python markup.py < notes.txt > notes.html

## Explanation

The program reads standard input, so the same script works on any text file through redirection, and prints to standard output so you can save the page anywhere. Escaping before adding <em> matters: if you did it the other way round, your <em> tags would turn into &lt;em&gt; and show up as text.

## Checklist

- Write markup.py that reads a text file from standard input and prints an HTML page with an h1 title and p paragraphs
- The first block is the <h1> title and every other block a <p>
- Each block is escaped with html.escape before <em> is added, so a < in the text can't make a tag
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
