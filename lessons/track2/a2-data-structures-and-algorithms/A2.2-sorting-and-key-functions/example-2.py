import heapq
from operator import itemgetter

staff = [("Cy", "sales", 50), ("Ada", "eng", 70), ("Ben", "eng", 70), ("Dee", "sales", 65), ("Eve", "eng", 55)]

by_name = sorted(staff, key=itemgetter(0), reverse=True)          # secondary: name, Z to A
by_salary = sorted(by_name, key=itemgetter(2), reverse=True)      # primary: salary, high to low
print([s[0] for s in by_salary])

print(heapq.nlargest(2, staff, key=itemgetter(2)))
print(sorted(staff, key=itemgetter(1, 2)))