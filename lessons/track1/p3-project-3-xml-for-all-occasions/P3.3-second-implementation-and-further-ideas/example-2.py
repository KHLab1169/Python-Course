pages = ["index.html", "recipes/tea.html", "recipes/scones.html", "about.html"]

def relative(from_page, to_page):
    depth = from_page.count("/")
    return "../" * depth + to_page

def menu(current):
    links = []
    for page in pages:
        label = page.rsplit("/", 1)[-1].removesuffix(".html").title()
        links.append(f"<b>{label}</b>" if page == current else f'<a href="{relative(current, page)}">{label}</a>')
    return " | ".join(links)

print(menu("index.html"))
print(menu("recipes/tea.html"))