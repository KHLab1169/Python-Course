# Conflict check

Write conflict(state, next_x) that says whether a queen in column next_x on the next row would be attacked by the queens already placed (state is a tuple of columns).

## Hints

- The new queen goes on row len(state). Loop over the queens already placed with enumerate(state) to get each row and column.
- Same column: the column numbers are equal. Same diagonal: the difference in columns equals the difference in rows.
- Return True as soon as one queen attacks the new square; return False after the loop if none did.

## Explanation

Rows can never clash because each row gets exactly one queen, so only columns and diagonals need checking. The diagonal test works because moving diagonally changes the row and the column by the same amount. A common mistake is forgetting abs() on the column difference, which only catches one of the two diagonal directions.
