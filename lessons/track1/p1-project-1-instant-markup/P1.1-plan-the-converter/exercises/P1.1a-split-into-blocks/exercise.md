# Split into blocks

Write a generator that reads a text file and yields blocks of lines separated by blank lines.

Call it `blocks(file)`, where `file` is an open text file.

## Hints

- A generator is a function that uses yield instead of return. Each yield hands one block back to the loop that is using it.
- Collect non-empty lines in a list. When you meet an empty line and the list is not empty, yield the joined lines and start a new list.
- Do not forget the last block: after the loop ends, yield whatever is still in the list. strip() each line to decide whether it is empty.

## Explanation

The generator remembers where it was between yields, so it can work through a huge file without loading it all. Several blank lines in a row are fine because a blank line only yields when the list has something in it. A common mistake is forgetting the final block when the text does not end with a blank line.

## Checklist

- Write a generator that reads a text file and yields blocks of lines separated by blank lines
- Several blank lines in a row don't produce empty blocks
- The last block is yielded even when the file doesn't end with a blank line
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
