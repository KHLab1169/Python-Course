# Every item from every page

An API returns its results a page at a time. await fetch_page(number) gives the list of items on page number (pages start at 1), and an empty list once you are past the last page.

Write an async generator all_items(fetch_page) that yields every item from every page, in order, and stops at the first empty page.

It must be lazy: fetch a page only when the loop asks for an item you don't have yet. A loop that stops after the first few items shouldn't cause any further pages to be fetched.

## Hints

- It is an async def with yield in it, so async for can loop over it.
- Keep a page number, starting at 1. In a loop: page = await fetch_page(number); stop if it is empty; yield each item; add 1 to number.
- Don't collect all the pages into a list first: yield each item as soon as you have its page.

## Explanation

The generator pauses at each yield until the loop asks for the next item, so pages are fetched just in time. That is what makes streaming large result sets cheap: memory holds one page at a time, and a consumer that only needs the first match costs one request. Collecting everything first would make the first item wait for the last page.
