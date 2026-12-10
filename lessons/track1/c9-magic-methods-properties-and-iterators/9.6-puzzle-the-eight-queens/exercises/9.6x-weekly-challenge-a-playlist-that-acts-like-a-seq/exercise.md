# Weekly challenge: A playlist that acts like a sequence

This challenge mixes chapter 9: a constructor, item access, a property and a generator.

Write a class Playlist built from a list of (title, seconds) tuples.

Specification:
- len(p) is the number of songs, and p[i] returns the title at index i.
- Looping over p yields the titles in order (write __iter__ as a generator).
- The property duration returns the total length as a string m:ss, for example "7:05".

Examples:
- p = Playlist([("Intro", 65), ("Song", 360)]): len(p) is 2, p[1] is "Song", list(p) is ["Intro", "Song"], p.duration is "7:05"

Edge cases: an empty playlist has duration "0:00"; p[-1] works like a list.

## Hints

- __len__ and __getitem__ just hand the work to the list of songs.
- A generator __iter__ loops over the songs and yields each title; it starts fresh on every loop.
- In duration, split the total seconds with // 60 and % 60, and format the seconds with :02d.

## Explanation

A generator method gives a new iterator each time you loop, so the playlist can be looped twice. Returning one stored iterator would be empty the second time. :02d pads 5 seconds to 05.
