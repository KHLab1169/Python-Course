# Menu loop

Add, search (case-insensitive substring), list and delete contacts from a text menu, kept in a dict of dicts.

## Hints

- Store everything in one dict: name -> {"phone": ..., "email": ...}.
- Write one small function per action (add, search, delete, show) that takes the dict as an argument, then a menu() loop that calls them.
- Search by lowercasing both the query and each name and testing query in name. Exit the loop on 'q' with break.

## Explanation

Each action is a function that receives the contacts dict, so it can be tested without the menu. The menu is a while True loop that reads a choice and dispatches to the right function. Lowercasing both sides makes search case-insensitive without changing how names are stored.
