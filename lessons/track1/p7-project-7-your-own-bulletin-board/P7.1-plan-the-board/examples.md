# Examples for P7.1

## Worked example: Rows that point at other rows

A column that holds another row's id is how a database stores a tree. Notice IS NULL: you cannot find empty values with = NULL.

## Example 1: A table where rows point at their parent

Each reply stores the id of its parent, so threads need no extra table. Note the last line: in SQL, `= NULL` is never true, so you must write `IS NULL` to find the top-level messages.

## Example 2: From rows to a printed tree

Grouping by `reply_to` gives a lookup from each message to its replies; `None` collects the thread starters. A recursive function then prints each message and, one level deeper, its replies.
