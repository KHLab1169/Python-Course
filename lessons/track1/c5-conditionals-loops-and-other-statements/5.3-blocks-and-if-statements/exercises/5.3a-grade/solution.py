score = int(input('Score (0-100): '))   # turn the typed text into a number

# Python checks each condition from the top and runs only the first true one
if score >= 90:
    grade = 'A'
elif score >= 80:
    grade = 'B'
elif score >= 70:
    grade = 'C'
elif score >= 60:
    grade = 'D'
else:
    grade = 'F'

print('Grade:', grade)

# Sample run:
# Score (0-100): 84
# Grade: B