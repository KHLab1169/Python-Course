# Phone book

Make a dictionary of three names and phone numbers. Ask for a name and print the number, or a polite message when the name is missing.

## Hints

- Write the dictionary with names as keys and phone numbers as values: {'Alice': '514-555-0101', ...}.
- phone_book[name] would crash with a KeyError for a missing name. phone_book.get(name, default) gives default instead.
- print(phone_book.get(name, 'Sorry, I have no number for ' + name)).

## Explanation

Looking up a key that is not in the dictionary with [] raises KeyError and stops the program; get with a default avoids the crash in one line. A common mistake is capitalisation: 'bob' and 'Bob' are different keys.
