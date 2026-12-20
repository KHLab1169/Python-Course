# An invoice builder

The starter has frozen dataclasses Line(sku, quantity, price) and Invoice(customer, lines, discount). An Invoice needs at least one line and a discount from 0 to 1, and has a total property.

Write InvoiceBuilder, so tests can make invoices in one readable chain:

- for_customer(name) sets the customer (default "customer1").
- with_line(sku="SKU-1", quantity=1, price="10.00") adds a line. The price is given as a string and stored as a Decimal.
- with_discount(fraction) sets the discount, given as a string like "0.1" (default no discount).
- Each of those returns the builder, so calls chain.
- build() returns a real Invoice whose lines is a tuple. With no lines added, it uses one default line, so InvoiceBuilder().build() is always valid. Building twice must give invoices that don't share lines, even if more lines are added in between.

## Hints

- Keep customer, a list of lines and the discount as attributes set in __init__.
- End every with_ method with return self.
- In build(), use the lines you have or a list with one default Line, and pass tuple(lines) to Invoice so later with_line calls can't change an invoice already built.

## Explanation

A test that needs "an invoice for ana with two lines and a 10% discount" now reads exactly like that, and everything it doesn't mention gets a valid default. Because build() goes through the real Invoice, an invalid combination, such as a discount of 2, fails with the same error the real code would give. Copying into a tuple keeps built invoices independent of the builder, so one builder can safely make several variations.
