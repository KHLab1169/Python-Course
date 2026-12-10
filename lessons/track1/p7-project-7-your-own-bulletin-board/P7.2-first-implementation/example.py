from jinja2 import Template     # the template engine Flask uses

tree = [
    {"name": "Fruit", "children": [
        {"name": "Apple", "children": []},
        {"name": "Pear", "children": [{"name": "Nashi", "children": []}]},
    ]},
    {"name": "Bread", "children": []},
]

page = Template("""<ul>
{%- for item in items recursive %}
<li>{{ item.name }}{% if item.children %}<ul>{{ loop(item.children) }}</ul>{% endif %}</li>
{%- endfor %}
</ul>""")
print(page.render(items=tree))
