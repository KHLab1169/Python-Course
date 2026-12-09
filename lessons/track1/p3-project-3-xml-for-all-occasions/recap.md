# Recap: Project 3: XML for all occasions

## Summary

- Describe a whole website in one XML file and generate the HTML from it.
- ElementTree loads the file as a tree you can loop over and search.
- SAX reads the file as a stream of events, which suits big files and step-by-step output.
- A dispatcher turns tag names into method calls, so new tags mean new methods, not longer if chains.
- Recursion and a stack of folders follow the nesting of the XML naturally.

## Functions

| Call | What it does |
| --- | --- |
| ET.parse / ET.fromstring | Read XML from a file or a string into elements. |
| element.get(name) / .tag / .text | Read an element's attributes, tag name and text. |
| element.iter(tag) / findall(tag) | Find elements anywhere below, or among direct children. |
| ET.tostring(element, encoding='unicode') | Turn an element back into markup. |
| xml.sax.parse(file, handler) | Stream through XML, calling handler methods. |
| ContentHandler.startElement / endElement / characters | The SAX events you override. |
| Path.mkdir(parents=True, exist_ok=True) | Create folders safely. |
| os.path.relpath(path, start) | A relative link from one page to another. |

## Next

Project 4 gathers information from other people's sites instead: headlines from several news feeds collected into one page.

## Explore further

- Highlight the current page in the navigation menu.
- Add a <style> element in website.xml that every page includes.
- Generate a sitemap.xml listing every page for search engines.
- Rebuild only the pages whose content changed since the last run.
