# Examples for P3.2

## Worked example: Creating folders and files with pathlib

The / operator joins path parts on every operating system. parents=True creates missing folders on the way, and exist_ok=True means running the program twice is not an error.

## Example 1: The whole first generator

Each directory element becomes a folder and each page a file, in the same nesting as the XML. `ET.tostring` turns the page's inner elements back into HTML text. `rglob` lists every generated file.

## Example 2: Checking the input before generating

A quick validation pass catches mistakes in the XML (here a duplicate page and a directory without a name; a page without a title would be reported too) with clear messages before any files are written. The same recursive walk serves a different purpose.
