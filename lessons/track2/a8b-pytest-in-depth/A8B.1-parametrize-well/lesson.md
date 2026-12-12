# Parametrize well

Turn copy-pasted tests into one table of cases with readable ids, mark single cases as expected failures, stack tables to test every combination, and run every test against more than one implementation with a parametrized fixture.

## Idea

A8.1 showed `@pytest.mark.parametrize`: one test function, many rows of arguments, one test per row. Used well, it turns ten near-identical tests into one table that reads like a specification, and adding a case becomes adding a line.

**Ids make failures readable.** By default pytest names each case from its values, such as `test_price[3-0.1-2.7]`. For short numbers that is fine; for strings, objects or long tuples the names become noise. Give each row a name with `ids=[...]`, or wrap a single row in `pytest.param(..., id="empty basket")`. The id is what you see in the report and what you type to rerun one case: `pytest "test_price.py::test_total[empty basket]"`.

**`pytest.param` also carries marks.** `pytest.param(0, -1, marks=pytest.mark.xfail(reason="bug 12"))` marks one row as an expected failure without splitting it into its own test, and `marks=pytest.mark.skipif(...)` skips one row on one platform.

**Stacked decorators multiply.** Two `parametrize` decorators on one test give every combination: 3 sizes and 2 colours make 6 tests. That is exactly right when every combination matters (every currency with every rounding rule) and wasteful when it doesn't. Many combinations are a sign that one test is checking two independent things.

**Parametrized fixtures run whole tests again.** `@pytest.fixture(params=["memory", "file"])` makes every test that uses the fixture run once per value, and `request.param` says which one this is. Use it to run the same suite against two implementations of one interface, such as an in-memory store and a file-backed one.

**When a table should become two tests.** If the rows need `if` statements inside the test (this row expects an error, that one a value), split them: one table for the values, one for the errors with `pytest.raises`. A test with branches in it hides which branch failed.

## How

- `@pytest.mark.parametrize("text, expected", [...], ids=["empty", "one word"])`.
- `pytest.param(value, expected, id="name", marks=pytest.mark.xfail(reason="..."))` for one row.
- Two stacked `parametrize` decorators: every combination of the two lists.
- `@pytest.fixture(params=[...], ids=[...])` with `request.param` inside: every test that uses it runs once per value.
- Rerun one case by its id: `pytest "test_file.py::test_name[the id]"`; `-v` lists every id.
- Values that need an error go in their own table, with `pytest.raises` in the test.

## Common mistakes

**Ids left to pytest for long values.** A failure called `test_parse[input17]` tells you nothing. Name rows that are not obvious from their values.

**`if` inside a parametrized test.** A row that expects an error and a row that expects a value need different tests. Branches in the test hide which path failed and make the table hard to read.

**Stacking tables by reflex.** Ten values times ten values is a hundred tests. Stack only when every combination is a real case.

**Mutable values shared between rows.** A list or dict written once in the decorator is the same object for every row; a test that changes it changes it for the rows that follow. Build a fresh one inside the test, or use a fixture.

## Key points

- One table per behaviour; one row per case.
- Name rows with `ids` or `pytest.param(..., id=...)`, so failures and reruns are readable.
- `pytest.param(..., marks=...)` marks one row as xfail or skip.
- Stacked `parametrize` gives every combination: use it on purpose.
- `@pytest.fixture(params=...)` runs every test that uses it once per implementation.
