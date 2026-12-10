# First implementation

Walk the XML and write one HTML file per page, creating folders as needed.

## Idea

The first implementation walks the XML with ElementTree and writes one HTML file per `page` element, creating a folder on disk for every `directory` element. The page's content is already HTML inside the XML, so the generator only has to wrap it in a full page with a `<title>` and write it to the right path.

`pathlib` makes the file work easy: `Path("site") / "recipes" / "tea.html"` builds the path, `mkdir(parents=True, exist_ok=True)` creates folders as needed, and `write_text` writes the file. Recursion again follows the structure: a function handles one element, calls itself for nested directories, and passes the current folder down.

Write the output into a separate folder (`site/`) that you can delete and regenerate at any time. Treating generated files as disposable, and the XML as the single source of truth, is how static site generators work.

## How

- `ET.parse("website.xml").getroot()` to start.
- For a directory: create the folder and recurse into it.
- For a page: join the inner HTML with `ET.tostring(child, encoding="unicode")` for each child, wrap it in a page template, write it.
- `Path.mkdir(parents=True, exist_ok=True)` creates nested folders.
- Generate into a dedicated output folder that can be rebuilt from scratch.

## Common mistakes

**Writing generated files into your source folder.** Keep output separate so it can be deleted and rebuilt.

**Using `elem.text` for page content.** It misses everything after the first child tag. Serialise the children with `ET.tostring`.

**Assuming every attribute exists.** Use `elem.get("name")` and validate.

## Key points

- Recursively walk the tree: directories become folders, pages become files.
- `pathlib` builds paths and creates nested folders.
- Generate into a disposable output folder from a single source file.
- Validate the input before writing anything.
