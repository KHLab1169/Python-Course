import re

# GitHub sends the next page's URL in a Link header instead of in the JSON body.
link = (
    '<https://api.github.com/repositories/1/issues?state=closed&page=2>; rel="next", '
    '<https://api.github.com/repositories/1/issues?state=closed&page=9>; rel="last"'
)

NEXT = re.compile(r'<([^>]+)>;\s*rel="next"')
LAST = re.compile(r'<([^>]+)>;\s*rel="last"')

print("next page:", NEXT.search(link).group(1))
print("last page:", LAST.search(link).group(1))

# On the final page there is no rel="next", so search() returns None and the loop stops.
final_page_link = '<https://api.github.com/repositories/1/issues?page=1>; rel="first"'
print("more pages?", NEXT.search(final_page_link) is not None)
