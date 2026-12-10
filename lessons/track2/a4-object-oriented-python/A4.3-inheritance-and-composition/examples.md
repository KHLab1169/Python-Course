# Examples for A4.3

## Worked example: Overriding and extending with super()

send is written once in the base class, but it calls whichever format the real object has. The MRO is the order Python searches for methods, ending at object.

## Example 1: super(), abstract methods and the MRO

`send` lives in the base class and calls `format`, which each subclass supplies; UrgentEmail extends Email's version through `super()`. The MRO shows the lookup order. Sms forgot `format`, and the abstract base class refused to create it at all, rather than failing later.

## Example 2: Composition: swapping behaviour at runtime

The report has an exporter and delegates to it. Switching formats was one assignment, and adding a new format is a new small class with an `export` method; with inheritance it would be a new Report subclass for every format, multiplied by every kind of report.
