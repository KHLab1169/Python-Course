# Restructure the suite

Needs: pip install pytest pytest-xdist pytest-randomly pytest-cov

Carry out your plan from A8B.Pa. Move booking.py into src/, split the tests into tests/unit/ and tests/integration/, and use fixtures from this chapter: a fixed today, a fake notifier that records messages, and a make_calendar factory. Replace the copied tests with tables that have ids and check error messages with match=. Make the storage round trip an integration test using tmp_path.

The finished suite must pass under pytest -n auto and with pytest-randomly, keep at least the old coverage, and run its unit tier in well under a second.

## Hints

- In pyproject.toml, pythonpath = ["src"] (under [tool.pytest.ini_options]) lets tests import booking without installing it.
- The notifier fixture can return a list and a function: a small class with a sent list and a __call__ method is tidy.
- Register an integration marker; pytestmark = pytest.mark.integration at the top of the integration test file marks all its tests.
- Compare pytest --cov=booking --cov-branch before and after.

## Explanation

Every test now builds exactly what it needs, so the order no longer matters and xdist can spread the tests across cores. Passing today and the fake notifier in removed the real date and the sleeping, which were most of the run time, and made it possible to check the notification itself. The tables and match= make each refusal a named row that also proves the right rule refused the booking.

## Checklist

- booking.py is in src/; tests are split into tests/unit and tests/integration
- conftest.py provides a fixed today, a recording notifier and a make_calendar factory
- Refused bookings are one table with ids, each checked with match=
- The storage round trip uses tmp_path and is marked integration
- pytest -n auto and pytest-randomly (several seeds) pass; coverage is no lower than before
