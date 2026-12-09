"""Hidden tests for exercise A14.7a, "Safe HTML and SQL with t-strings".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('html escapes values, not the markup')
def test_html_escapes_values_not_the_markup():
    name = '<script>alert("x")</script>'
    got = html(t'<p class="greet">Hi {name}!</p>')
    assert got == '<p class="greet">Hi &lt;script&gt;alert(&quot;x&quot;)&lt;/script&gt;!</p>', 'Escape the interpolated value with html.escape(..., quote=True) and keep the template text as it is; got ' + repr(got)


@case('html applies conversions and format specs')
def test_html_applies_conversions_and_format_specs():
    price, item = 1234.5, "Tom's tea"
    got = html(t'<td>{item!r}</td><td>{price:,.2f}</td>')
    assert got == '<td>&quot;Tom&#x27;s tea&quot;</td><td>1,234.50</td>', 'Apply !r and :,.2f as an f-string would, then escape; got ' + repr(got)
    assert html(t'{3}') == '3' and html(t'') == '', 'Numbers become text; an empty template gives an empty string'


@case('nested templates are not escaped twice')
def test_nested_templates_are_not_escaped_twice():
    user = 'Ada & Grace'
    row = t'<li>{user}</li>'
    got = html(t'<ul>{row}</ul>')
    assert got == '<ul><li>Ada &amp; Grace</li></ul>', 'A Template inside a template is rendered with html() itself, so its tags stay tags and its values are escaped once; got ' + repr(got)


@case('html refuses plain strings')
def test_html_refuses_plain_strings():
    name = 'x'
    try:
        html(f'<p>{name}</p>')
    except TypeError:
        pass
    else:
        raise AssertionError('html() must raise TypeError for a str: an f-string has already lost the difference between markup and values')


@case('sql uses placeholders')
def test_sql_uses_placeholders():
    name, min_hours = "O'Brien", 20
    got = sql(t'SELECT * FROM staff WHERE name = {name} AND hours >= {min_hours}')
    assert got == ('SELECT * FROM staff WHERE name = ? AND hours >= ?', ["O'Brien", 20]), 'Each value becomes ? and goes into the parameter list, in order; got ' + repr(got)
    assert sql(t'SELECT 1') == ('SELECT 1', []), 'No values: no parameters'


@case('sql works with sqlite3 and nested templates')
def test_sql_works_with_sqlite3_and_nested_templates():
    import sqlite3
    db = sqlite3.connect(':memory:')
    db.execute('CREATE TABLE staff (name TEXT, hours INT)')
    db.executemany('INSERT INTO staff VALUES (?, ?)', [('Ada', 30), ("Robert'); DROP TABLE staff;--", 5)])
    evil = "Robert'); DROP TABLE staff;--"
    where = t'name = {evil}'
    q, p = sql(t'SELECT hours FROM staff WHERE {where}')
    assert (q, p) == ('SELECT hours FROM staff WHERE name = ?', [evil]), 'A nested template adds its own text and parameters; got ' + repr((q, p))
    assert db.execute(q, p).fetchall() == [(5,)], 'The query runs safely and finds the row'
    assert db.execute('SELECT COUNT(*) FROM staff').fetchone()[0] == 2, 'The table is still there'


@case('sql refuses plain strings')
def test_sql_refuses_plain_strings():
    try:
        sql('SELECT * FROM staff')
    except TypeError:
        pass
    else:
        raise AssertionError('sql() must raise TypeError for a str')
