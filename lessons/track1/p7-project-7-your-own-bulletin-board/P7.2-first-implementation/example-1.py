from jinja2 import Template

threads = [
    {"id": 1, "subject": "Best tea?", "replies": [
        {"id": 2, "subject": "Green, obviously", "replies": [
            {"id": 3, "subject": "No, black!", "replies": []}]},
        {"id": 5, "subject": "Rooibos", "replies": []}]},
    {"id": 4, "subject": "Lost umbrella", "replies": []},
]

template = Template("""<ul>
{%- for m in threads recursive %}
<li><a href="/view/{{ m.id }}">{{ m.subject }}</a>
{%- if m.replies %}<ul>{{ loop(m.replies) }}</ul>{% endif %}</li>
{%- endfor %}
</ul>""")
print(template.render(threads=threads))