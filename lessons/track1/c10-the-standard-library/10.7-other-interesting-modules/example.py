import itertools
import logging
import statistics
from collections import Counter
from datetime import date, timedelta

print(Counter("mississippi").most_common(2))       # most frequent letters
print(list(itertools.combinations("ABC", 2)))      # every pair
print(date(2026, 10, 31) + timedelta(days=30))     # date arithmetic
print(statistics.median([3, 9, 4, 8]))             # the middle value

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
logging.info("All done")