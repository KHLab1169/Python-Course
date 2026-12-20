# Factories for the importer's tests

The starter has a working import_contacts. Write the two helpers its tests will use:

- make_row(**overrides) returns a valid row as a dictionary of strings with the keys name, email and phone. Every call gives a different email (and so does not count as a duplicate), and the default phone is valid. Any of the three keys can be overridden; any other name raises TypeError naming it.
- to_csv(rows, columns=COLUMNS) returns CSV text: a header row with the columns, then one line per row, quoted correctly so values containing commas, quotes or newlines survive. Keys in a row that aren't in columns are left out. Passing columns lets a test write a file with a missing or reordered column.

So import_contacts(to_csv([make_row(), make_row()])) imports two contacts with no errors, and import_contacts(to_csv([make_row(name="Lima, Ana")])) imports a contact named "Lima, Ana".

## Hints

- itertools.count(1) for a number per row, used in the email and the phone, such as f"person{n}@example.com" and f"555{n:07d}".
- csv.DictWriter(out, fieldnames=list(columns), extrasaction="ignore") writing into io.StringIO handles quoting and leaves out extra keys. writeheader(), then writerows(rows).
- Check set(overrides) - set(COLUMNS) first, and raise TypeError if it isn't empty.

## Explanation

With these two helpers, a test of the importer is one line of setup that states its point: to_csv([make_row(email="x@y.com"), make_row(email="X@Y.com ")]) is obviously a duplicate test. The factory keeps every other value valid and unique, so a test fails only for the reason it is about. Using the csv module for writing means names with commas, and the quoting rules in general, are handled the same way the importer reads them.
