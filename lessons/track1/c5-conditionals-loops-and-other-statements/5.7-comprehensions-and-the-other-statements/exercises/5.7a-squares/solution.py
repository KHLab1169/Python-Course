squares = [n * n for n in range(1, 11)]
print(squares)

# The if at the end keeps only the values that pass the test
even_squares = [n * n for n in range(1, 11) if n * n % 2 == 0]
print(even_squares)