# Examples for A9B.3

## Worked example: Paging through results lazily

The generator fetched a page only when the loop needed more items. The loop stopped after five items, so the third page was never requested. With aclosing, the generator's finally ran the moment the loop ended.

## Example 1: An async context manager for a connection

The connection was opened on the way into the block and closed on the way out, and the close also ran when the second block raised, because the yield sits inside try/finally.

## Example 2: A class-based async iterator

__anext__ awaited between items and raised StopAsyncIteration at the end, which is exactly what async for needs. The async comprehension collected every item into a list.
