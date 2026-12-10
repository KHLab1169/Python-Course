import re


def links(html):
    out = []
    for href in re.findall(r'href="([^"]*)"', html):
        href = href.strip()
        if href and not href.startswith("#") and href not in out:
            out.append(href)
    return out


# HTMLParser not used
