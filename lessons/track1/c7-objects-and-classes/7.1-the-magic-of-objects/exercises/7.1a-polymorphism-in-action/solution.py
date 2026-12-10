# The same operations work on different kinds of sequences.
word = "spam"
numbers = [1, 2, 3]
pair = (4, 5)

print(len(word), len(numbers), len(pair))      # 4 3 2
print(word + "!", numbers + [4], pair + (6,))   # + joins two of the same kind


def double(seq):
    """Return the sequence joined to itself, whatever kind it is."""
    return seq + seq


print(double(word))       # spamspam
print(double(numbers))    # [1, 2, 3, 1, 2, 3]
print(double(pair))       # (4, 5, 4, 5)