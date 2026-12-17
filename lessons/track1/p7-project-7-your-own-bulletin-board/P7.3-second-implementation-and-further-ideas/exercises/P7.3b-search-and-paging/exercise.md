# Search and paging

Add a search box and show 10 threads per page.

The database is `board.db`. The list at `/` takes `?q=` for the search, which looks in the subject and the text, and `?page=`.

## Hints

- Read ?q= and ?page= with request.args.get. For the page number use type=int and never let it go below 1.
- SQL can do the paging: ORDER BY id DESC LIMIT ? OFFSET ?, where the offset is (page - 1) * 10. Run a COUNT(*) query too so you know how many pages there are.
- For searching, use LIKE with a pattern built as f"%{q}%" and passed as a placeholder value. Keep q in the Newer and Older links so paging works inside search results.

## Explanation

LIMIT and OFFSET make the database return only the rows for one page, so the page stays fast however many messages there are. The search pattern goes in as a placeholder value just like any other input, so a search for % or a quote cannot break the query. The page count rounds up with (total + 9) // 10, a common trick for integer division that rounds up. Forgetting to carry q into the page links is the usual bug: page 2 of a search suddenly shows everything.

## Checklist

- Add a search box and show 10 threads per page
- Ten threads per page, and a page number below 1 or not a number goes to page 1
- The search goes in as a placeholder, so % or a quote can't break the query
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
