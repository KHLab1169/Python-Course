# Examples for 11.1

## Worked example: Write, add, read: the three basic modes

write does not add a newline for you, so each line ends with \n. Reading in binary mode gives bytes (the b'...' value), which is what you want for images and other non-text files.

## Example 1: The basic modes in action

`"a"` kept Monday's line and added Tuesday's, and UTF-8 handles the tick mark. `"x"` protects an existing file. Simply opening with `"w"` emptied the diary even though nothing was written, which is why `"w"` deserves care. Each file is closed when we are done; the next lesson shows `with`, which does that for you.

## Example 2: Text versus binary

In text mode the file holds 5 characters; in binary mode it is 6 bytes, because é takes two bytes in UTF-8. Decoding the bytes gives the text back. Copying in binary mode reproduces the file exactly, which is how you should copy images or other non-text files.
