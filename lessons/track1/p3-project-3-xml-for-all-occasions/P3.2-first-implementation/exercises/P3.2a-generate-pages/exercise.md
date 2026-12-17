# Generate pages

Write a program that creates an HTML file for each page element, with a header and footer around its content.

Read `website.xml` and write the files in the folder `public`, all next to each other.

## Hints

- Loop over root.iter('page'). The page content is the page element's children; turn each child back into text with ET.tostring(child, encoding='unicode').
- Write a header string (doctype, <title>, opening <body>) and a footer string, and put the content between them.
- Name each file after the page's name attribute plus .html, inside an output folder such as public.

## Explanation

ET.tostring turns an element back into markup, including its children and the text after it, so the page's HTML comes out as you wrote it. This version puts every page in one folder, so two pages with the same name in different directories would overwrite each other; P3.2b fixes that.

## Checklist

- Write a program that creates an HTML file for each page element, with a header and footer around its content
- Every page element gets its own .html file, named after its name attribute
- Each file has the header, the page's own content and the footer, and opens in a browser
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
