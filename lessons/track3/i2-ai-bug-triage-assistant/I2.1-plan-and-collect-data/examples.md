# Examples for I2.1

## Worked example: Following GitHub's Link header to page through results

Following rel="next" until it disappears is safer than counting pages yourself, because the server decides the page size and the query string. Pull requests also come back from the issues endpoint, so a real fetcher has to filter them out.

## Example 1: Following the Link header, with rate-limit awareness

The next page's URL comes from the `Link` header, not the body, and the loop stops when no `next` link remains. Pull requests (issue 2) were dropped, since GitHub's issues endpoint includes them. The page dictionary stands in for real responses so the example runs offline.

## Example 2: Cleaning reports and splitting by time

Templates and markdown symbols are stripped, the component comes from the labels, and duplicate links are extracted with a forgiving pattern ("Duplicate of #101", "dup of #180"). The split is by creation date, so the evaluation set contains only reports newer than everything the system learned from, as in real use.
