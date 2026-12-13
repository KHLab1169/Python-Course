import random

RANKS = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
SUITS = ["C", "D", "H", "S"]


class Card:
    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit

    def __repr__(self):
        return f"{self.rank}{self.suit}"

    def _key(self):
        return SUITS.index(self.suit), RANKS.index(self.rank)

    def __eq__(self, other):
        return isinstance(other, Card) and self._key() == other._key()

    def __lt__(self, other):
        return self._key() < other._key()


class Deck:
    def __init__(self):
        self._cards = [Card(r, s) for s in SUITS for r in RANKS]

    def __len__(self):
        return len(self._cards)

    def __getitem__(self, index):
        return self._cards[index]

    def __iter__(self):
        return iter(self._cards)

    def shuffle(self, rng=random):
        rng.shuffle(self._cards)

    def deal(self, n):
        hand, self._cards = self._cards[:n], self._cards[n:]
        return hand


if __name__ == "__main__":
    deck = Deck()
    print(len(deck), deck[0], deck[-1], deck[:3])
    deck.shuffle(random.Random(1))
    hand = deck.deal(5)
    print("hand:", hand, "sorted:", sorted(hand), "left:", len(deck))
    assert len(deck) == 47
    assert sorted(hand) == sorted(hand, key=lambda c: (RANKS.index(c.rank), SUITS.index(c.suit)))
    assert Card("A", "S") in Deck()
