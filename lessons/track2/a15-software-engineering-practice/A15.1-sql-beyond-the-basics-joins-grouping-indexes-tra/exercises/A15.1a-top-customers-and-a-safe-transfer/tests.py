"""Hidden tests for exercise A15.1a, "Top customers and a safe transfer".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('top spenders, biggest first')
def test_top_spenders_biggest_first():
    import sqlite3
    conn = sqlite3.connect(":memory:")
    conn.executescript("""
    CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT);
    CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER, total_cents INTEGER);
    CREATE TABLE accounts (id INTEGER PRIMARY KEY, balance INTEGER);
    INSERT INTO customers VALUES (1, 'Ada'), (2, 'Grace'), (3, 'Linus'), (4, 'Zed');
    INSERT INTO orders VALUES (1, 1, 500), (2, 1, 700), (3, 2, 2000), (4, 3, 1200);
    INSERT INTO accounts VALUES (1, 1000), (2, 50);
    """)
    conn.commit()
    got = [tuple(r) for r in top_customers(conn, 2)]
    assert got == [('Grace', 1, 2000), ('Ada', 2, 1200)], 'Expected Grace (1 order, 2000) then Ada (2 orders, 1200); got ' + repr(got)


@case('ties go by name, and customers without orders count')
def test_ties_go_by_name_and_customers_without_orders_cou():
    import sqlite3
    conn = sqlite3.connect(":memory:")
    conn.executescript("""
    CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT);
    CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER, total_cents INTEGER);
    CREATE TABLE accounts (id INTEGER PRIMARY KEY, balance INTEGER);
    INSERT INTO customers VALUES (1, 'Ada'), (2, 'Grace'), (3, 'Linus'), (4, 'Zed');
    INSERT INTO orders VALUES (1, 1, 500), (2, 1, 700), (3, 2, 2000), (4, 3, 1200);
    INSERT INTO accounts VALUES (1, 1000), (2, 50);
    """)
    conn.commit()
    got = [tuple(r) for r in top_customers(conn, 10)]
    assert got == [('Grace', 1, 2000), ('Ada', 2, 1200), ('Linus', 1, 1200), ('Zed', 0, 0)], 'Ada and Linus tie on 1200, so the name decides; Zed has no orders and shows 0 and 0 (use a LEFT JOIN); got ' + repr(got)


@case('transfer moves the money')
def test_transfer_moves_the_money():
    import sqlite3
    conn = sqlite3.connect(":memory:")
    conn.executescript("""
    CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT);
    CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER, total_cents INTEGER);
    CREATE TABLE accounts (id INTEGER PRIMARY KEY, balance INTEGER);
    INSERT INTO customers VALUES (1, 'Ada'), (2, 'Grace'), (3, 'Linus'), (4, 'Zed');
    INSERT INTO orders VALUES (1, 1, 500), (2, 1, 700), (3, 2, 2000), (4, 3, 1200);
    INSERT INTO accounts VALUES (1, 1000), (2, 50);
    """)
    conn.commit()
    transfer(conn, 1, 2, 300)
    assert conn.execute('SELECT balance FROM accounts ORDER BY id').fetchall() == [(700,), (350,)], 'After moving 300 the balances should be 700 and 350'


@case('not enough money changes nothing')
def test_not_enough_money_changes_nothing():
    import sqlite3
    conn = sqlite3.connect(":memory:")
    conn.executescript("""
    CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT);
    CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER, total_cents INTEGER);
    CREATE TABLE accounts (id INTEGER PRIMARY KEY, balance INTEGER);
    INSERT INTO customers VALUES (1, 'Ada'), (2, 'Grace'), (3, 'Linus'), (4, 'Zed');
    INSERT INTO orders VALUES (1, 1, 500), (2, 1, 700), (3, 2, 2000), (4, 3, 1200);
    INSERT INTO accounts VALUES (1, 1000), (2, 50);
    """)
    conn.commit()
    try:
        transfer(conn, 2, 1, 80)
    except ValueError:
        pass
    else:
        raise AssertionError('Moving more than the balance raises ValueError')
    assert conn.execute('SELECT balance FROM accounts ORDER BY id').fetchall() == [(1000,), (50,)], 'A failed transfer must leave both balances as they were'


@case('unknown account and bad amount')
def test_unknown_account_and_bad_amount():
    import sqlite3
    conn = sqlite3.connect(":memory:")
    conn.executescript("""
    CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT);
    CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER, total_cents INTEGER);
    CREATE TABLE accounts (id INTEGER PRIMARY KEY, balance INTEGER);
    INSERT INTO customers VALUES (1, 'Ada'), (2, 'Grace'), (3, 'Linus'), (4, 'Zed');
    INSERT INTO orders VALUES (1, 1, 500), (2, 1, 700), (3, 2, 2000), (4, 3, 1200);
    INSERT INTO accounts VALUES (1, 1000), (2, 50);
    """)
    conn.commit()
    for args, exc in (((1, 99, 10), LookupError), ((99, 1, 10), LookupError), ((1, 2, 0), ValueError), ((1, 2, -5), ValueError)):
        try:
            transfer(conn, *args)
        except exc:
            pass
        else:
            raise AssertionError(f'transfer{args} should raise {exc.__name__}')
    conn.rollback()
    assert conn.execute('SELECT balance FROM accounts ORDER BY id').fetchall() == [(1000,), (50,)], 'Nothing may change when a transfer is refused (check both accounts before updating)'


@case('values are passed as parameters', static=True)
def test_values_are_passed_as_parameters():
    import re
    assert not re.search(r'execute\(\s*f[\'\"]', code) and '.format(' not in code and '%s' not in code, 'Pass values with ? placeholders and a tuple, never by building the SQL string'
