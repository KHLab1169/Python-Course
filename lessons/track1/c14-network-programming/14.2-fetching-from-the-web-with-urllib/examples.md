# Examples for 14.2

## Worked example: Fetching a page from a local test server

Before trying this, start a tiny web server in a folder holding an index.html: run python -m http.server 8000 there and leave it running. read() gives bytes, so decode them to get text. The same code works with any real address, such as https://www.python.org.

## Example 1: Fetching from a small local web server

The example starts Python's built-in web server in a thread so it can fetch a real page without the internet. The response has a status, headers and a body; the title is cut out with `find` and slicing. A missing page raises an HTTPError with code 404.

## Example 2: Downloading with error handling

The bytes are written to a file opened with `"wb"`. A missing file gives an HTTPError; after the server shuts down, the connection itself fails with a URLError. HTTPError is caught first because it is a kind of URLError.
