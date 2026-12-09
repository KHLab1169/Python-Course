# Make change for 297 cents with as few coins as possible
cents = 297
dollars = cents // 100      # full dollars
left = cents % 100          # what is left: 97
quarters = left // 25       # full quarters in what is left
left = left % 25            # left after the quarters
dimes = left // 10
left = left % 10
print(dollars, "dollars,", quarters, "quarters,", dimes, "dimes,", left, "cents")
