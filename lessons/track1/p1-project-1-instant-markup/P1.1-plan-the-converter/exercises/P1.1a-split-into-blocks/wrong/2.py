import io


def get_blocks(file):
    """Yield each block of text in file. Blocks are separated by blank lines."""
    block = []                      # lines of the block we are building
    for line in file:               # a file gives us one line at a time
        if line.strip():            # the line has some text in it
            block.append(line.strip())
        elif block:                 # a blank line ends the current block
            yield "\n".join(block)
            block = []              # start collecting the next block
    if block:                       # the file may not end with a blank line
        yield "\n".join(block)


if __name__ == "__main__":
    sample = io.StringIO("Title\n\nFirst paragraph,\nstill first.\n\n\nSecond paragraph.")
    for number, block in enumerate(get_blocks(sample), start=1):
        print(number, repr(block))
    # With a real file:  with open("notes.txt") as f: for b in get_blocks(f): ...
