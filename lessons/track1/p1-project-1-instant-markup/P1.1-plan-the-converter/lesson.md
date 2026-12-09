# Plan the converter

Decide the conventions (first block as the title, blank lines between paragraphs, lines starting with - as list items, *word* for emphasis) and the tools: reading lines, generators and re.sub.

## Idea

The first project turns plain text into HTML, like a tiny version of Markdown. The planning step matters more than the code: before writing anything, decide the **conventions** your converter understands. A sensible first set: the first block is the title, blank lines separate paragraphs, lines starting with `- ` are list items, and `*word*` means emphasis. Writing these down turns a vague goal ("make a web page from text") into concrete rules you can implement and test one at a time.

Then pick the tools. Text naturally splits into **blocks** separated by blank lines, and a **generator** is ideal for producing them one at a time: it reads lines, collects them until a blank line, yields the block and carries on. `re.sub` handles inline markup like emphasis by finding a pattern and replacing it. `html.escape` is essential too: characters like `<` and `&` in the input must become `&lt;` and `&amp;`, or they break the page.

This "rules plus tools" plan is how most real programs start. It keeps the first implementation small and gives you a checklist to test against.

## How

- Write down the input conventions before coding: title, paragraphs, lists, emphasis.
- Split the text into blocks at blank lines with a generator.
- Escape text with `html.escape` before adding any tags.
- Use `re.sub(r"\*(.+?)\*", r"<em>\1</em>", text)` for inline emphasis.
- Keep a small sample input file to test every rule.

## Common mistakes

**Adding tags before escaping.** Your own `<em>` would then be escaped too. Escape the text, then add markup.

**Greedy patterns.** `\*(.+)\*` matches across several emphasised words. Use `.+?`.

**Starting to code without written rules.** You will keep changing what the input means. Decide the conventions first.

## Key points

- Plan the input conventions before writing code.
- A generator splits text into blocks one at a time.
- Escape with `html.escape`, then add markup with `re.sub`.
- Keep a sample file that exercises every rule.
