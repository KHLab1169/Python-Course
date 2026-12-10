# Examples for P4.2

## Worked example: What failure looks like

These are the two failures a feed reader meets most: the site cannot be reached, or it sends something that is not valid XML. Each raises its own exception, so you can give the user a useful message for each.

## Example 1: Fetch, parse, show, with a local test server

A local server stands in for the news site, so the program can be run repeatedly while developing. Each function does one job, which makes the next step (several sources) easy.

## Example 2: One broken feed must not stop the others

The broken feed raises ET.ParseError, which is caught and reported with the feed's name; the loop carries on with the next feed. An empty feed is not an error, just a feed with no items.
