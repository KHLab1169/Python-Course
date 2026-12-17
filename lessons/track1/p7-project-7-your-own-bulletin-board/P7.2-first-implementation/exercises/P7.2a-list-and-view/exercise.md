# List and view

Flask pages for the threaded list and for viewing one message.

The database is `board.db`. The list is at `/` and message 3 is at `/message/3`. Write `build_threads(rows)`, which returns the messages that start a thread. Each message is a dictionary with a list `replies`.

## Hints

- Start from the thread-building idea in P7.1b, but build nested dictionaries with a replies list instead of printing.
- In the template, write {% for msg in threads recursive %} and inside it {{ loop(msg.replies) }} wrapped in a <ul> when there are replies.
- The view route takes the id from the address with /message/<int:message_id>, fetches that one row with a ? placeholder, and calls abort(404) if it is missing.

## Explanation

build_threads makes one pass to index every message by id and a second to attach each one to its parent, so the template only has to walk the tree. The <int:...> part of the route converts the id to a number and rejects anything that is not one. A common mistake is forgetting the 404 check, which crashes the page when someone types an id that does not exist.

## Checklist

- Flask pages for the threaded list and for viewing one message
- The list shows every thread with its replies nested under them
- A message id that doesn't exist gives a 404
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
