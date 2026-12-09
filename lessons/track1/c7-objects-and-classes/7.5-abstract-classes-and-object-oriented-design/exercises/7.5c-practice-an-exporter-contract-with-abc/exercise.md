# Practice: An exporter contract with abc

Write an abstract class Exporter and two concrete exporters.

Specification:
- Exporter inherits from ABC and has an abstract method export(rows), where rows is a list of dictionaries with the same keys.
- CsvExporter.export(rows) returns the rows as CSV text: a header line with the keys, then one line per row, values joined with commas, lines joined with \n.
- LinesExporter.export(rows) returns one line per row in the form key=value;key=value, lines joined with \n.
- Creating Exporter() directly must raise TypeError.

Examples:
- CsvExporter().export([{"item": "tea", "qty": 2}]) returns "item,qty\ntea,2"
- LinesExporter().export([{"item": "tea", "qty": 2}]) returns "item=tea;qty=2"

Edge cases: an empty list exports as an empty string with both exporters.

## Hints

- from abc import ABC, abstractmethod; mark export with @abstractmethod.
- The CSV header is the keys of the first row; str() each value before joining.
- Handle the empty list before reading rows[0].

## Explanation

An abstract base class turns "every exporter must have export" into a rule Python enforces when an object is created. Each concrete class only supplies the format, and new formats can be added without touching code that uses an Exporter.
