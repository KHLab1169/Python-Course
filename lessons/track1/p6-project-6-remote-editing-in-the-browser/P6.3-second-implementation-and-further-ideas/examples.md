# Examples for P6.3

## Worked example: Storing a password safely

The stored hash cannot be turned back into the password, yet check_password_hash can still tell whether a typed password matches. Werkzeug comes with Flask, so there is nothing extra to install.

## Example 1: Storing a password safely

The stored text contains no trace of the password, yet it can still check one. Hashing the same password twice gives different results, because each hash includes a random **salt**; that stops attackers from using precomputed tables.

## Example 2: Logging in once, with a guard and backups

Saving was refused with 401 (Unauthorized) until the right password was given; after that the session cookie, which the test client keeps like a browser, let each save through. Every save first copied the previous version, so versions 1 and 2 are both recoverable.
