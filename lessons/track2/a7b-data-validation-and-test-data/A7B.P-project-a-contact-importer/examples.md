# Examples for A7B.P

## Worked example: Why the csv module writes the file

Joining with commas split "Lima, Ana" into two columns, so the row came back with the wrong name and an extra value. csv.DictWriter quoted the field, and DictReader read it back exactly.
