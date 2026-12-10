# Table to data

Parse a small HTML table into a list of dictionaries.

## Hints

- Keep a list of rows. Start a new row on <tr> and a new cell on <td> or <th>.
- Use a flag that is True between the start and end of a cell, and add text in handle_data only while it is True.
- Use the first row as the keys and zip it with each later row to build dict(zip(headers, row)).

## Explanation

Each <tr> starts a new list and each cell adds an empty string that handle_data fills in, so the structure of the rows follows the structure of the table. Adding to the current cell (+=) instead of replacing it matters, because the parser can deliver the text of one cell in several pieces.
