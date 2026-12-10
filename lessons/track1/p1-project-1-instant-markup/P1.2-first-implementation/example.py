import html

title = "My <first> page"
paragraphs = ["Hello & welcome.", "This page was written by Python."]

body = "\n".join(f"<p>{html.escape(p)}</p>" for p in paragraphs)
page = f"""<html>
<head><title>{html.escape(title)}</title></head>
<body>
<h1>{html.escape(title)}</h1>
{body}
</body>
</html>"""
print(page)
