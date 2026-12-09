# Top three

Use heapq to find the three smallest and three largest numbers in a list, and use a deque to keep only the last five items added.

## Hints

- heapq.nsmallest(3, numbers) and heapq.nlargest(3, numbers) do exactly what their names say.
- deque comes from collections. Give it maxlen=5 when you create it.
- Append items one by one to the deque and print it after each append: once it is full, the oldest item falls off the other end.

## Explanation

A heap keeps the smallest item easy to reach, which makes "top few" questions fast even for huge lists. A deque with maxlen is a neat way to keep a short history, such as the last five commands a user typed.
