# Examples for A10A.4

## Worked example: Notes with accounts

The notes package now has users, and each note an owner. `auth` handles login and logout; `pages` only shows and edits the logged-in user's notes. `try_it.py` turns CSRF protection on (`TestingConfig` switches it off for the tests in A10A.5) and takes the token from each form the way a browser would. Notice: the POST without a token is refused before the password is even checked; an unknown user gets the same message as a wrong password; `next=//evil.example` is ignored; and Bob gets a 404 for Ada's note, not a 403. The stored hash starts with its method and settings; the rest is the salt and the hash.
