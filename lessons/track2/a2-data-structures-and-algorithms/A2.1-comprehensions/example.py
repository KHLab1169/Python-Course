words = ["apple", "Banana", "cherry", "date", "Elderberry"]
lengths = {w.lower(): len(w) for w in words}
initials = {w[0].lower() for w in words}
long_upper = [w.upper() for w in words if len(w) > 5]
print(lengths)
print(sorted(initials), long_upper)

matrix = [[1, 2, 3], [4, 5, 6]]
flat = [x for row in matrix for x in row]
transposed = [[row[i] for row in matrix] for i in range(3)]
print(flat, transposed)

# a generator expression: values are produced one at a time, no list is built
print(sum(n * n for n in range(1_000_000)))