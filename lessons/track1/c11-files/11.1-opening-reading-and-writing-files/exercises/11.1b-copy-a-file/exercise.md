# Copy a file

Copy a text file into a new file, then do the same in binary mode for an image.

## Hints

- Text copy: read the whole source with read(), then write that string to a new file opened with "w".
- Binary copy works the same way with "rb" and "wb". The content is bytes instead of a string.
- To check the copy, compare the two files' contents, or their sizes with os.path.getsize.

## Explanation

Text mode may change line endings and decodes characters, which can damage an image. Binary mode copies every byte unchanged, so use it for anything that is not plain text. For real programs, shutil.copyfile does the whole job in one line.
