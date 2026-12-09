# Write website.xml

Write an XML file describing a site with a home page and a folder of two interest pages, each with a title and some HTML content.

## Hints

- Start with one root element, for example <website>, that contains everything else.
- Use <page name="..." title="..."> for each page and <directory name="..."> for a folder that holds pages. The HTML content of a page goes inside the page element.
- Every tag you open must be closed, and attribute values need quotes. Check the file by parsing it: python -c "import xml.etree.ElementTree as ET; ET.parse('website.xml')".

## Explanation

The structure of the XML mirrors the structure of the site: directories hold pages, pages hold their own HTML. Because the page content is written as XML too, it must be well formed, so <br> has to be written <br/>. If parsing fails, the error message gives the line and column of the problem.

## Checklist

- Write an XML file describing a site with a home page and a folder of two interest pages, each with a title and some HTML content
