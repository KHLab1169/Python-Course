# First implementation

A single script that reads text and writes HTML with a title, paragraphs and emphasis.

## Idea

The first implementation should be the simplest program that follows the plan from end to end: read text from standard input, split it into blocks, turn the first block into a `<h1>` title and the rest into paragraphs, apply emphasis, and write a complete HTML page. Do not build for every future feature yet; get one working path, run it on your sample file, and look at the result in a browser.

Reading from **standard input** (`sys.stdin`) instead of a fixed file name makes the script work like a classic command-line tool: `python markup.py < notes.txt > notes.html`. The program does not need to know where the text comes from or where the page goes, which keeps it flexible.

A simple version also tells you where the design is weak. When you add a rule for lists, you will notice the code turning into a pile of `if` statements. That discomfort is useful information for the second implementation.

## How

- Read all input with `sys.stdin.read()` (or loop over `sys.stdin`).
- Wrap the output in a full page: `<html>`, `<head>` with a `<title>`, and `<body>`.
- First block → `<h1>`; blocks starting with `- ` → a `<ul>` list; everything else → `<p>`.
- Apply escaping and emphasis to every block.
- Run it with redirection: `python markup.py < in.txt > out.html`.

## Common mistakes

**Trying to support every format in version one.** Get one path working end to end first.

**Forgetting the title's own escaping.** The `<title>` needs escaping as much as the body.

**Hard-coding the input file name.** Reading `sys.stdin` lets the script work with any file via redirection.

## Key points

- Build the simplest end-to-end version first and look at the output.
- `sys.stdin.read()` plus redirection makes a flexible command-line tool.
- `all()` checks that every line of a block follows a rule.
- The pain points of version one guide the design of version two.
