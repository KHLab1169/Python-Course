# Import the CSV

Write import_contacts(text). text is a CSV file with a header row containing name, email and phone columns (in any order and any case, possibly with spaces around the names, and possibly with other columns, which are ignored). Return a tuple (contacts, errors): a list of Contact objects for the valid rows, in file order, and a list of messages for the invalid ones.

For each row, first normalize: strip every value, lower-case the email, and keep only the digits of the phone. Then check, collecting every problem in the row:

- "name: must not be empty"
- "email: not a valid address: 'the normalized email'", unless it has exactly one @, something before it, a dot after it, and no spaces
- "phone: must have 7 to 15 digits: 'the phone as written'", unless the phone is empty (allowed) or has 7 to 15 digits and no letters
- "email: duplicate of row N", if an earlier valid row had the same normalized email (checked only when the row is otherwise valid)

Each message starts with "row N: ", where N is the spreadsheet row: the header is row 1, the first contact row 2. A missing column is a problem with the whole file: raise ValueError("header: missing column email") (several missing columns are listed with ", " in the order name, email, phone).

## Hints

- csv.DictReader(io.StringIO(text)). Clean its fieldnames (strip and lower-case each) and assign them back, then loop with enumerate(reader, start=2).
- row.get("phone") or "" protects you from short rows, where DictReader gives None.
- Keep a dictionary from email to row number for duplicates, and only add a row to it when the row was imported.

## Explanation

The importer keeps everything good and explains everything bad, in the terms the person uses: spreadsheet row numbers and column names. Normalizing first means harmless differences (spaces, capitals, phone punctuation) never become errors, and the duplicate check compares normalized emails, so "Ana@Example.com" and "ana@example.com " are recognized as the same person. A bad header raises instead, because no row can be read correctly without it.
