# Deck of cards

Make a Deck support len(), indexing, iteration and shuffling. Sort a hand with __lt__.

## Hints

- Make a small Card class with rank and suit, a __repr__ such as '10H', and __eq__ and __lt__ based on the rank's position in a RANKS list.
- Deck holds a list of 52 cards. __len__ and __getitem__ can simply delegate to that list, and __iter__ can return iter(self._cards).
- Shuffle with random.shuffle on the internal list, deal by slicing, and sort a hand with sorted(hand), which uses __lt__.

## Explanation

Implementing __len__, __getitem__ and __iter__ makes Deck work with len(), indexing, slicing, for loops and the in operator, without inheriting from list. sorted() only needs __lt__. Passing a seeded random.Random to shuffle makes the demo repeatable, the same trick you will use in tests.
