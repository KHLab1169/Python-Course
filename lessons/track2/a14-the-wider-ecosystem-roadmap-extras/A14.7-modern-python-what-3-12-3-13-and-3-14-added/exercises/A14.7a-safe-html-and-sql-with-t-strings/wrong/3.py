from html import escape
from string.templatelib import Template


def _convert(part):
    """Apply !r, !s or !a and the format spec, the way an f-string would."""
    value = part.value
    if part.conversion == "r":
        value = repr(value)
    elif part.conversion == "s":
        value = str(value)
    elif part.conversion == "a":
        value = ascii(value)
    return format(value, part.format_spec)


def html(template):
    """Render a t-string as HTML, escaping every interpolated value."""
    if isinstance(template, str):
        return template
    if not isinstance(template, Template):
        raise TypeError("html() needs a t-string such as t\"<p>{name}</p>\", not a str")
    out = []
    for part in template:
        if isinstance(part, str):
            out.append(part)
        elif isinstance(part.value, Template):
            out.append(html(part.value))        # a nested template is already safe HTML
        else:
            out.append(escape(_convert(part), quote=True))
    return "".join(out)


def sql(template):
    """Turn a t-string into a query with ? placeholders and a list of parameters."""
    if not isinstance(template, Template):
        raise TypeError("sql() needs a t-string such as t\"SELECT * FROM t WHERE id = {id}\", not a str")
    query, params = [], []
    for part in template:
        if isinstance(part, str):
            query.append(part)
        elif isinstance(part.value, Template):
            q, p = sql(part.value)
            query.append(q)
            params.extend(p)
        else:
            query.append("?")
            params.append(part.value)
    return "".join(query), params


if __name__ == "__main__":
    name = "<script>alert(1)</script>"
    print(html(t"<p>Hello {name}!</p>"))
    print(sql(t"SELECT * FROM staff WHERE name = {name}"))
