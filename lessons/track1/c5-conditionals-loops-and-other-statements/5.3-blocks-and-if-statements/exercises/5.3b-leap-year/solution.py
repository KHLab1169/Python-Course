year = int(input('Year: '))

if year % 400 == 0:          # e.g. 2000: a century divisible by 400
    leap = True
elif year % 100 == 0:        # e.g. 1900: other centuries are not leap years
    leap = False
elif year % 4 == 0:          # e.g. 2024: ordinary leap years
    leap = True
else:
    leap = False

print(year, 'is a leap year' if leap else 'is not a leap year')

# Sample run:
# Year: 1900
# 1900 is not a leap year