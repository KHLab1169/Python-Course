# Practice: A playlist with item access

Write a class Playlist that behaves like a sequence of song titles.

Specification:
- Playlist(titles) copies the list it is given.
- len(p) gives the number of songs; p[i] gives a title (negative indexes and slices work like a list; a slice returns a list).
- p[i] = title replaces a song, but raises TypeError if title is not a str.
- del p[i] removes a song.

Examples:
- p = Playlist(["Halo", "Hey Jude"]); len(p) is 2; p[-1] is "Hey Jude"
- p[0] = "Imagine" replaces Halo

Edge cases: changing the playlist never changes the list that was passed in; p[0] = 42 raises TypeError.

## Hints

- Store a copy: self._titles = list(titles).
- Pass the index straight to the inner list in __getitem__, so negatives and slices work for free.
- Check isinstance(title, str) in __setitem__ before changing anything.

## Explanation

Each piece of familiar syntax calls one special method, and delegating to an inner list gives negative indexes, slices, for loops and in without extra code. Copying the input protects the caller's list.
