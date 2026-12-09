"""Hidden tests for exercise A4.2b, "Deck of cards".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('len, indexing and iteration')
def test_len_indexing_and_iteration():
    d = Deck()
    assert len(d) == 52, 'A new deck should have 52 cards'
    assert isinstance(d[0], Card) and isinstance(d[-1], Card), 'Indexing should return Card objects'
    assert sum(1 for _ in d) == 52, 'Iterating should give 52 cards'


@case('cards sort by rank')
def test_cards_sort_by_rank():
    hand = [Card('K', 'H'), Card('2', 'S'), Card('A', 'C'), Card('10', 'D')]
    ranks = [c.rank for c in sorted(hand)]
    assert ranks == ['2', '10', 'K', 'A'], f'sorted(hand) should order by rank, got {ranks}'


@case('shuffle keeps every card')
def test_shuffle_keeps_every_card():
    d = Deck()
    before = sorted(d)
    d.shuffle()
    assert len(d) == 52 and sorted(d) == before, 'Shuffling should keep the same 52 cards'
