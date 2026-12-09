# Recap: Project 7: Your own bulletin board

## Summary

- A reply_to column that holds another row's id is enough to store threaded conversations.
- Build nested data in Python, then let a recursive template loop draw the tree.
- Placeholders keep user input out of your SQL, and templates keep it out of your HTML.
- Redirect after a successful form post so a page refresh does not post twice.
- LIMIT, OFFSET and COUNT(*) let the database do the work of paging and searching.

## Functions

| Call | What it does |
| --- | --- |
| sqlite3.connect(path) | Opens (or creates) a database file. |
| conn.row_factory = sqlite3.Row | Lets you read columns by name. |
| cursor.lastrowid | The id of the row you just inserted. |
| WHERE column IS NULL | Finds rows with an empty value. |
| LIMIT ? OFFSET ? | Returns only one page of rows. |
| column LIKE ? | Matches text against a pattern with % wildcards. |
| {% for x in items recursive %} ... loop(children) | Repeats a template block for nested data. |
| redirect(url_for(...)) | Sends the browser to another page. |
| request.values.get(name, type=int) | Reads a value from the address or the form, converted to a number. |
| markupsafe.escape(text) | Escapes HTML characters by hand. |
| tempfile.mkstemp() | Creates a temporary file, handy for test databases. |

## Next

Project 8 leaves the web browser behind and has programs on different computers call each other's functions directly to share files.

## Explore further

- Let readers mark messages as read and show unread ones in bold.
- Add a simple login so only registered people can post.
- Show how long ago each message was posted ("5 minutes ago").
- Allow a little formatting, such as *bold*, by escaping first and then adding tags.
- Add an RSS feed of the newest threads, tying back to Project 4.
