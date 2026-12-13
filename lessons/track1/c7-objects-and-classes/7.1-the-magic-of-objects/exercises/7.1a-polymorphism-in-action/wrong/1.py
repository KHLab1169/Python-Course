word = "spam"
numbers = [1, 2, 3]
pair = (4, 5)
print(len(word), len(numbers), len(pair))
print(word + "!", numbers + [4], pair + (6,))


def double(seq):
    seq.append(seq)
    return seq


print(double(numbers))
