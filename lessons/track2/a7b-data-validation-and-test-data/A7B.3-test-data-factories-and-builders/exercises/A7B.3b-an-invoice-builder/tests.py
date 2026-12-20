"""Hidden tests for exercise A7B.3b, "An invoice builder".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('A default invoice is valid')
def test_a_default_invoice_is_valid():
    invoice = InvoiceBuilder().build()
    assert isinstance(invoice, Invoice), f"build() should return an Invoice, got {invoice!r}"
    assert invoice.customer == "customer1" and len(invoice.lines) == 1, f"the default invoice should be for 'customer1' with one line, got {invoice}"
    assert invoice.total == Decimal("10.00"), f"the default invoice should total 10.00, got {invoice.total}"


@case('Calls chain and set what they say')
def test_calls_chain_and_set_what_they_say():
    from decimal import Decimal

    invoice = InvoiceBuilder().for_customer("ana").with_line("A-1", 2, "2.50").with_line("B-2").with_discount("0.1").build()
    assert invoice.customer == "ana", f"for_customer('ana') should set the customer, got {invoice.customer!r}"
    assert invoice.lines == (Line("A-1", 2, Decimal("2.50")), Line("B-2", 1, Decimal("10.00"))), f"got lines {invoice.lines}"
    assert invoice.total == Decimal("13.50"), f"(2 * 2.50 + 10.00) * 0.9 is 13.50, got {invoice.total}"


@case('Built invoices are independent')
def test_built_invoices_are_independent():
    builder = InvoiceBuilder().with_line("A-1")
    first = builder.build()
    second = builder.with_line("B-2").build()
    assert isinstance(first.lines, tuple), "lines should be a tuple"
    assert len(first.lines) == 1 and len(second.lines) == 2, f"the first invoice should keep its one line after more are added, got {len(first.lines)} and {len(second.lines)}"


@case('Invalid combinations still fail validation')
def test_invalid_combinations_still_fail_validation():
    try:
        InvoiceBuilder().with_discount("2").build()
    except ValueError as error:
        assert str(error).startswith("discount"), f"expected the discount error, got {error}"
    else:
        raise AssertionError("a discount of 2 should make build() raise ValueError")
