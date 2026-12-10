# Print the first five post titles from a public JSON API.
import requests

URL = "https://jsonplaceholder.typicode.com/posts"

try:
    response = requests.get(URL, timeout=10)   # never wait forever
    response.raise_for_status()                # turn 404 or 500 answers into an exception
except requests.RequestException as error:
    print("Could not get the posts:", error)
else:
    posts = response.json()                    # a list of dictionaries
    print(f"Got {len(posts)} posts. The first five titles:")
    for post in posts[:5]:
        print(f"{post['id']}. {post['title']}")

# Sample run:
# Got 100 posts. The first five titles:
# 1. sunt aut facere repellat provident occaecati excepturi optio reprehenderit
# 2. qui est esse
# ...
